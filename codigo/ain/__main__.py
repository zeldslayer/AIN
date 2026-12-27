import argparse
import os
from pathlib import Path
from .catalog import Catalog, migrate


def main():
    parser = argparse.ArgumentParser(description='AIN Vanilla Edition — AIN-03')
    base = Path(os.getenv('LOCALAPPDATA', str(Path.home() / '.local' / 'share')))
    parser.add_argument('--db', type=Path, default=base / 'AIN' / 'catalog.sqlite3')
    parser.add_argument('--migrate', action='store_true', help='Migrar explícitamente v1 a v2, con copia previa')
    args = parser.parse_args()
    if args.migrate:
        print(f'Copia previa: {migrate(args.db)}')
        return
    from .typography import create_application
    from .gui import MainWindow
    args.db.parent.mkdir(parents=True, exist_ok=True)
    app = create_application()
    with Catalog(args.db) as catalog:
        window = MainWindow(catalog)
        window.show()
        raise SystemExit(app.exec())


if __name__ == '__main__':
    main()
