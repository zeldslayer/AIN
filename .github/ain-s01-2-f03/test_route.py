"""Exercise actual workflow conditions with independent event scenarios."""
import os
import json
import tempfile
from pathlib import Path
import re
import unittest
from unittest.mock import patch
import run_ci

ROOT=Path(os.environ.get('AIN_ROUTE_ROOT',Path(__file__).resolve().parents[2]))
WORKFLOW=ROOT/'.github/workflows/ain-ci.yml'

def workflow_route(event, branch, base='main', same_repo=True):
    # Evaluate the narrow, literal GitHub expression grammar used by these env flags.
    values={'github.event_name':event,'github.head_ref':branch if event=='pull_request' else '',
            'github.base_ref':base if event=='pull_request' else '',
            'github.ref_name':branch,'github.repository':'zeldslayer/AIN',
            'github.event.pull_request.head.repo.full_name':'zeldslayer/AIN' if same_repo else 'other/AIN'}
    source=WORKFLOW.read_text()
    flags={}
    for key,expr in re.findall(r'^      (S01_[A-Z0-9_]+|LEGACY): \$\{\{ (.*?) \}\}$',source,re.M):
        def comparison(term):
            m=re.fullmatch(r"(github\.[\w.]+) (==|!=) (github\.[\w.]+|'[^']*')",term.strip())
            if not m: raise AssertionError('unsupported expression: '+term)
            left,op,right=m.groups()
            a=values[left]; b=values[right] if right.startswith('github.') else right[1:-1]
            return (a==b) if op=='==' else (a!=b)
        flags[key]=any(all(comparison(t) for t in part.split(' && ')) for part in expr.split(' || '))
    # The real steps' guards select the actual execution route.
    guards={}
    for name,guard in re.findall(r'^      - name: (.*?)\n        if: (.*?)$',source,re.M):
        guards[name]=guard
    def enabled(name):
        guard=guards.get(name)
        if guard is None: return False
        def check(term):
            m=re.fullmatch(r"env\.(\w+) (==|!=) 'true'",term)
            if not m: raise AssertionError(term)
            key,op=m.groups()
            return flags.get(key,False) if op=='==' else not flags.get(key,False)
        return all(check(t) for t in guard.split(' && '))
    return tuple(name for name in ('PQA-01 entrada','PQA-01 entrada V3 DOC PR','PQA-01 F03 integral','Rechazar ruta no autorizada') if enabled(name))

class RouteTests(unittest.TestCase):
    def test_internal_s012_pr_selects_only_successor(self):
        self.assertEqual(workflow_route('pull_request','ain-s01/s01-2'),('PQA-01 F03 integral',))

    def test_existing_doc_pr(self):
        self.assertEqual(workflow_route('pull_request','ain-s01/preparacion-cierre'),('PQA-01 entrada V3 DOC PR',))

    def test_legacy_routes(self):
        for branch in ('wf-infra-01/ci-v1.103.4','ain-03/cierre-v1.103.4'):
            for event in ('push','pull_request'):
                with self.subTest(branch=branch,event=event):
                    self.assertEqual(workflow_route(event,branch),('PQA-01 entrada',))

    def test_unapproved_routes_fail_closed(self):
        for branch,base,internal in [('ain-s01/s01-3','main',True),('ain-s01/s01-2','main',False),('ain-s01/s01-2','other',True)]:
            with self.subTest(branch=branch,base=base,internal=internal):
                self.assertEqual(workflow_route('pull_request',branch,base,internal),('Rechazar ruta no autorizada',))

    def test_both_events_invoke_same_integral_runner(self):
        for file in ('ain-ci.yml','ain-s01-2.yml'):
            text=(ROOT/'.github/workflows'/file).read_text()
            self.assertIn('run: python -B .github/ain-s01-2-f03/run_ci.py',text)
        self.assertIn('pull_request:\n    branches: [main]',WORKFLOW.read_text())
        self.assertIn('push:\n    branches: [ain-s01/s01-2]',(ROOT/'.github/workflows/ain-s01-2.yml').read_text())

    def test_stale_pr_event_base_is_rejected_before_any_commands(self):
        with tempfile.TemporaryDirectory() as t:
            event=Path(t)/'event.json'
            event.write_text(json.dumps({'pull_request':{'base':{'sha':'0'*40}}}))
            with patch.dict(os.environ,{'GITHUB_EVENT_NAME':'pull_request','GITHUB_EVENT_PATH':str(event)}), patch.object(run_ci.subprocess,'check_output',return_value='b3a192d5d834db43a26db4cd9cd06b67527516f3\n'), patch.object(run_ci,'run') as command:
                with self.assertRaises(SystemExit):
                    run_ci.main()
                command.assert_not_called()

    def test_integral_runner_calls_historical_profiles_and_current_product(self):
        # Observe command boundary without owning a GitHub runner.
        calls=[]
        def record(*args,cwd=run_ci.ROOT):
            calls.append((tuple(map(str,args)),Path(cwd)))
        with patch.dict(os.environ,{'GITHUB_EVENT_NAME':'push'}), patch.object(run_ci,'run',side_effect=record), patch.object(run_ci.subprocess,'check_output',return_value='b3a192d5d834db43a26db4cd9cd06b67527516f3\n'):
            run_ci.main()
        add={Path(a[-2]).name:a[-1] for a,c in calls if a[:3]==('git','worktree','add')}
        self.assertEqual(add['v2'],'4b14d4bc2229e8568bd3cdb4ca4641c985d33415')
        self.assertEqual(add['f02'],'a2166fc2989cbf53523bdfec9d8bdb7afd09f5a0')
        self.assertTrue(any(c.name=='v2' and '.github/ain-cierre' in a for a,c in calls))
        self.assertTrue(any(c.name=='f02' and '.github/ain-s01-2-f02/gate.py' in a and 'salida' in a for a,c in calls))
        self.assertTrue(any(c==run_ci.ROOT/'codigo' and 'tests' in a for a,c in calls))
        self.assertTrue(any(c==run_ci.ROOT and '.github/ain-s01-2-f03/gate.py' in a and 'salida' in a for a,c in calls))

if __name__=='__main__': unittest.main()
