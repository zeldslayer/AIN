"""Fail-closed CI sequence for the authorized S01.4.3 execution push."""
from pathlib import Path
import subprocess
import sys
import tempfile
import os
import json

ROOT=Path(__file__).resolve().parents[2]
F03='.github/ain-s01-2-f03'
PREP='.github/ain-s01-3-plan'
PREVIOUS='.github/ain-s01-3'
PREV34='.github/ain-s01-3-4'
CLOSURE='.github/ain-s01-3-cierre'
PLAN='.github/ain-s01-4-plan'
RAT='.github/ain-s01-4-rat'
PREV42='.github/ain-s01-4-2'
EXEC='.github/ain-s01-4-3'
MAIN='8384da7553d05330968fdac4b0363359edbb6fca'
HISTORY={
    'v1':'6e124bfa5db8540fc75d47920dc55406dd79fac0',
    'v2':'4b14d4bc2229e8568bd3cdb4ca4641c985d33415',
    'doc':'f4e013ba0104d309c8e1e661ca2812ff278c54b7',
    'pr':'3c5e6e5f67c09cd2619adcb05de59d663ca118d4',
    's010':'1475a60d13c725812c01c7912074b2d31f76c315',
    's011':'32a5f8e726762632b0830c2fe8e04b1848368399',
    's012':'a87ec435381a331e005355a31ce35f03839f8732',
    'f02':'a2166fc2989cbf53523bdfec9d8bdb7afd09f5a0',
    'f03':'055b2aec10a8b6fd618d75a67553d19996883867',
    'prep':'a26598b025508234f9bd9067ccd5b67a5316a3d0',
    's0133':'2fcbe3377d4ce1056f944a812d49ef2dedd14e3b',
    'rat41':'4be2bd2f4b814fd7c3acacb3de65009fca65161c',
    's0142':'ed974b4642bc30d8f26f1ceefc6e312d17828a98',
    'plan41':'b8d7696251154863d27dd1dbf3d14056b36e057b',
    'closure':'9f003800b40be2a495c2cd0a46ef0a1a12b77147',
    's0134':'9a907c7a67a1e7bb587181007f77e47262c2c18c',
}

def run(*args,cwd=ROOT):
    print(f'CI {cwd.name}: '+ ' '.join(map(str,args)),flush=True)
    subprocess.run([str(a) for a in args],cwd=cwd,check=True)

def py(*args,cwd=ROOT):
    run(sys.executable,'-B',*args,cwd=cwd)

def suite(path,expected,cwd=ROOT,pattern='test_gate.py',warnings=False):
    # Enforce actual discovery and execution counts: zero tests must never pass.
    script=("import sys,unittest; "
            "suite=unittest.defaultTestLoader.discover(sys.argv[1],pattern=sys.argv[2]); "
            "n=int(sys.argv[3]); "
            "result=unittest.TextTestRunner(verbosity=2).run(suite); "
            "sys.exit(0 if result.wasSuccessful() and result.testsRun==n and not result.skipped else 1)")
    py(*(['-W','always::ResourceWarning'] if warnings else []),'-c',script,path,pattern,str(expected),cwd=cwd)

def verify_product_ids(prep):
    script=("import json,unittest; "
            "suite=unittest.defaultTestLoader.discover('tests',pattern='test_*.py'); "
            "walk=lambda s:[t.id() for t in s] if all(not isinstance(t,unittest.TestSuite) for t in s) else "
            "[i for t in s for i in (walk(t) if isinstance(t,unittest.TestSuite) else [t.id()])]; "
            "print(json.dumps(sorted(walk(suite))))")
    def discover(cwd):
        return json.loads(subprocess.check_output([sys.executable,'-B','-c',script],cwd=cwd,text=True).splitlines()[-1])
    historical=discover(prep/'codigo')
    current=discover(ROOT/'codigo')
    added=['test_s01_4_3_ui.FamilyIntegrationTests.'+name for name in (
        'test_all_five_contracts_and_four_divisions',
        'test_auxiliary_rules_and_neutral',
        'test_distinct_assets_explicit_confirmation_and_history',
        'test_new_open_and_explicit_division_context',
        'test_nonroad_candidates_cannot_use_road_editor',
        'test_road_ground_draft_through_all_contracts')]
    if len(historical)!=87 or len(set(historical))!=87 or sorted(historical+added)!=current:
        raise SystemExit('identidades de producto distintas')
    print('PASS: 87 identidades de producto históricas + 6 pruebas T04-01/03/05–08',flush=True)

def verify_gate_ids():
    script=("import unittest; s=unittest.defaultTestLoader.discover('.',pattern='test_gate.py'); "
            "print('\\n'.join(t.id() for group in s for case in group for t in case))")
    found=subprocess.check_output([sys.executable,'-B','-c',script],cwd=ROOT/EXEC,text=True).splitlines()
    expected={f'test_gate.GateTests.{name}' for name in (
        'test_exact_diff','test_product_protected','test_history_protected','test_extra_or_missing',
        'test_mode','test_event','test_population','test_authorization','test_literal_changed','test_disposition_changed','test_profile')}
    if len(found)!=len(expected) or set(found)!=expected:
        raise SystemExit('identidades de controles nuevos distintas')

def main():
    actual=subprocess.check_output(['git','rev-parse','refs/remotes/origin/main'],cwd=ROOT,text=True).strip()
    if actual!=MAIN: raise SystemExit('main cambió: revalidar base autorizada')
    py(EXEC+'/gate.py','entrada')
    with tempfile.TemporaryDirectory(prefix='ain-s01-4-3-',dir=ROOT.parent) as t:
        views={key:Path(t)/key for key in HISTORY}
        added=[]
        try:
            for key,sha in HISTORY.items():
                run('git','worktree','add','--detach',views[key],sha)
                added.append(views[key])
            for key,folder in [('f02','ain-s01-2-f02'),('s012','ain-s01-2'),('s011','ain-s01-1'),('s010','ain-s01-exec')]:
                for mode in ('entrada','salida'):
                    py(f'.github/{folder}/gate.py',mode,cwd=views[key])
            for mode in ('entrada','salida'):
                py('.github/ain-s01-pr/gate.py',mode,'--pr-base',HISTORY['v2'],
                   '--doc-worktree',views['doc'],'--main-worktree',views['v2'],cwd=views['pr'])
            for key,folder,count in [('v1','ain-infra',8),('v2','ain-cierre',10),('doc','ain-s01',7),('pr','ain-s01-pr',7),
                               ('s010','ain-s01-exec',7),('s011','ain-s01-1',7),('s012','ain-s01-2',7),('f02','ain-s01-2-f02',9)]:
                suite(f'.github/{folder}',count,cwd=views[key])
            verify_product_ids(views['s0142'])
            suite('tests',93,cwd=ROOT/'codigo',pattern='test_*.py',warnings=True)
            for mode in ('entrada','salida'):
                py(F03+'/gate.py',mode,cwd=views['f03'])
            suite(F03,13,cwd=views['f03'],pattern='test_*.py')
            suite(PREP,9,cwd=views['prep'],pattern='test_*.py')
            suite(PREVIOUS,9,cwd=views['s0133'],pattern='test_*.py')
            suite(PREV34,12,cwd=views['s0134'],pattern='test_*.py')
            verify_gate_ids()
            suite(CLOSURE,15,cwd=views['closure'],pattern='test_*.py')
            suite(PLAN,9,cwd=views['plan41'],pattern='test_*.py')
            suite(RAT,11,cwd=views['rat41'],pattern='test_*.py')
            suite(PREV42,11,cwd=views['s0142'],pattern='test_*.py')
            suite(EXEC,11,pattern='test_*.py')
            py(EXEC+'/gate.py','salida')
        finally:
            for view in reversed(added):
                run('git','worktree','remove','--force',view)
    print('PASS: secuencia CI S01.4.3 integral',flush=True)

if __name__=='__main__': main()
