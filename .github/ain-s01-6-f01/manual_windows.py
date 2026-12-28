"""Native manual evidence launcher; test catalog is disposable, not production."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'codigo'))
BASE = '39b8eea641c27dec50ce56fce276e01fc891c41d'

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--probe', action='store_true', help='diagnostic only, never manual acceptance')
    args = p.parse_args()
    if not args.probe and (sys.platform != 'win32' or os.environ.get('QT_QPA_PLATFORM', '').lower() not in ('', 'windows')):
        p.error('T04-09 requires native Windows, not offscreen')
    sha = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    if not args.probe:
        subprocess.run(['git','merge-base','--is-ancestor',BASE,sha],cwd=ROOT,check=True)
        allowed = {'codigo/ain/gui.py': 'bc8b1ccf7bac7414edbd50fda9a41b0be83fff635dfed315596d41c67cce05ea', 'codigo/tests/test_s01_6_f01.py': '681fdaaa129743699b2de0eaf0cc65a9d9bd0ebab222c9b9ef6bb55a96b11c4a'}
        changed = set(subprocess.check_output(['git','diff','--name-only',BASE,sha,'--','codigo'],cwd=ROOT,text=True).splitlines())
        if changed != set(allowed) or any(hashlib.sha256(subprocess.check_output(['git','show',sha+':'+p],cwd=ROOT)).hexdigest() != h for p,h in allowed.items()):
            p.error('candidato F01 no coincide con código sellado')
        subprocess.run(['git','diff','--exit-code','HEAD','--','codigo'],cwd=ROOT,check=True)
        if subprocess.check_output(['git','status','--porcelain','--untracked-files=all','--','codigo'],cwd=ROOT,text=True).strip():
            p.error('codigo must be clean')
    args.out.mkdir(parents=True, exist_ok=False)
    from ain.catalog import Catalog
    from ain.domain import Candidate, Datum
    from ain.ground import Ground, Strip
    from ain.typography import create_application
    from ain.gui import MainWindow
    from PySide6.QtCore import QTimer, qVersion
    from PySide6.QtGui import QShortcut, QKeySequence, QFontInfo
    app = create_application()
    if not args.probe and app.platformName() != 'windows':
        p.error('Qt platform is not native Windows')
    with tempfile.TemporaryDirectory(prefix='ain-s016-') as td, Catalog(Path(td)/'manual.sqlite3') as catalog:
        for division, family, ai in [('Roads','Roads','RoadAI'),('Auxiliary Networks','Quays','QuayAI'),('Auxiliary Networks','Flood Walls','FloodWallAI'),('Auxiliary Networks','Canals','CanalAI'),('Auxiliary Networks','Fences','DecorationWallAI'),('Props',None,None),('Decals',None,None)]:
            kw = dict(family=Datum('conocido',family,reason='fixture'), family_reference='fixture:manual', ai=Datum('conocido',ai), shader=Datum('desconocido',reason='fixture')) if family else {}
            candidate = Candidate(division, 'SYNTHETIC '+(family or division), 'fixture', **kw)
            if family == 'Roads':
                candidate = candidate.with_ground(Ground('1.5',(Strip('a','Calzada','8'),)))
            saved = catalog.create(candidate)
            print(saved.as_id, division, family, ai, 'shader desconocido/ausente', flush=True)
        w = MainWindow(catalog)
        w.lookup.setText('AS-000001')
        w.open_button.click()
        w.show()
        count = 0
        request = [1100,650]
        def snapshot():
            nonlocal count
            count += 1
            screen = w.screen()
            record = dict(sequence=count,utc=datetime.now(timezone.utc).isoformat(),commit=sha,
                mode='probe_not_acceptance' if args.probe else 'native_manual_unrated',
                os=platform.platform(),qt=qVersion(),platform=app.platformName(),
                font=QFontInfo(app.font()).family(), font_point_size=QFontInfo(app.font()).pointSizeF(),
                screen=screen.name(),logical_dpi=screen.logicalDotsPerInch(),dpr=w.devicePixelRatioF(),
                last_requested=request,client=[w.size().width(),w.size().height()],minimum=[w.minimumWidth(),w.minimumHeight()],
                central=[w.centralWidget().width(),w.centralWidget().height()],
                context=w.family_context.currentText(),division=w.division.currentText(),
                identity=w.identity.text(),name=w.name.text(),code=w.code.text(),
                geometry_sha256=hashlib.sha256(w.geometry.toPlainText().encode()).hexdigest(),
                ground_enabled=w.ground_button.isEnabled(),width_enabled=w.width.isEnabled(),
                save_visible=w.save_button.isVisible(),selector_visible=w.family_context.isVisible())
            image = args.out / f'client-{count:03}.png'
            if not w.grab().save(str(image)):
                raise RuntimeError('capture failed')
            record['image']=image.name
            with (args.out/'mediciones.jsonl').open('a',encoding='utf-8') as f:
                f.write(json.dumps(record,ensure_ascii=False)+'\n')
            print(json.dumps(record,ensure_ascii=False),flush=True)
        def resize_target():
            request[:] = [1100,650]
            w.showNormal()
            w.resize(*request)
            QTimer.singleShot(250,snapshot)
        shortcuts = [QShortcut(QKeySequence('F8'),w),QShortcut(QKeySequence('F9'),w)]
        shortcuts[0].activated.connect(snapshot)
        shortcuts[1].activated.connect(resize_target)
        print('F9: solicitar 1100×650 y capturar; F8: capturar tamaño actual. Cerrar ventana al terminar.',flush=True)
        QTimer.singleShot(250,resize_target)
        if args.probe:
            QTimer.singleShot(1000,w.close)
        return app.exec()

if __name__ == '__main__':
    raise SystemExit(main())
