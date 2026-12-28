"""One fail-closed CI sequence shared by push and pull_request."""
from pathlib import Path
import subprocess
import sys
import tempfile
import os
import json

ROOT=Path(__file__).resolve().parents[2]
F03='.github/ain-s01-2-f03'
PREP='.github/ain-s01-3-plan'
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

def main():
    if os.environ.get('GITHUB_EVENT_NAME')=='pull_request':
        event=json.loads(Path(os.environ['GITHUB_EVENT_PATH']).read_text(encoding='utf-8'))
        if event['pull_request']['base']['sha']!=MAIN:
            raise SystemExit('base del evento PR distinta de main autorizado')
    actual=subprocess.check_output(['git','rev-parse','refs/remotes/origin/main'],cwd=ROOT,text=True).strip()
    if actual!=MAIN: raise SystemExit('main cambió: revalidar base autorizada')
    py(PREP+'/gate.py','entrada')
    with tempfile.TemporaryDirectory(prefix='ain-f03-',dir=ROOT.parent) as t:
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
            suite('tests',71,cwd=ROOT/'codigo',pattern='test_*.py',warnings=True)
            for mode in ('entrada','salida'):
                py(F03+'/gate.py',mode,cwd=views['f03'])
            suite(F03,13,cwd=views['f03'],pattern='test_*.py')
            suite(PREP,9,pattern='test_*.py')
            py(PREP+'/gate.py','salida')
        finally:
            for view in reversed(added):
                run('git','worktree','remove','--force',view)
    print('PASS: secuencia CI S01.3 PREP integral',flush=True)

if __name__=='__main__': main()
