# AGENTS.md — Pyrengine

Guidance for AI agents (and humans) working in this repository.

## Project overview

Pyrengine is a personal blog application written in Python using Flask and
SQLAlchemy. It runs on the `pyrengine` package (Flask app created via
`create_app()` in `pyrengine/__init__.py`).

- Python >= 3.13, Flask 3.1.3, Flask-SQLAlchemy 3.1.1, Flask-Migrate 4.1.0.
- PostgreSQL backend (psycopg2); storage files live under `storage/`.

## Layout

- `pyrengine/` package: `__init__.py` (app factory), `extensions.py` (db, etc.),
  `wsgi.py`, `models/` (db models + `migrations/` Alembic versions),
  `blog/` and `admin/` (blueprints: routes + templates), `utils/`, `templates/`,
  `static/`, `translations/`, `examples/` (sample configs).
- Root-level `storage/` holds runtime data (backups, images) — do not commit.
- `development.cfg` — local config (copy from `pyrengine/examples/development.cfg`).

## Environment

See `DEVELOPMENT.md`. Typical setup:

```sh
python -m venv .venv && source .venv/bin/activate
pip install -e .
cp pyrengine/examples/development.cfg ./
make init-db        # flask db upgrade + flask init-db
make run            # FLASK_APP=pyrengine, FLASK_HOST=127.0.0.1
```
To run python commands use virtualenv environment installed in `.venv` directory inside project directory. Halt if there is no `.venv` directory.

Environment vars: `PYRENGINE_SETTINGS` (path to config file), `FLASK_ENV=development`.

## Commands

Use the `Makefile`:

- `make run` — start the dev app
- `make flask-shell` — Flask CLI shell (db access, etc.)
- `make init-db` — apply migrations and seed sample data
- `make babel-collect` / `make babel-compile` — update and compile translations
- `make build` — create a wheel in `dist/`

`flask db upgrade` / `flask init-db` for database bootstrap. Database reset:
see `DEVELOPMENT.md` (drop tables, drop `alembic_version`, re-init).

## Working rules

- Configuration: `pyrengine/examples/development.cfg` is the reference; read it
  before changing config or storage paths.
- Database changes: use Alembic via Flask-Migrate (`flask db migrate`). Do not
  hand-edit `pyrengine/models/migrations/versions/`.
- Translations: edit via `make babel-collect` then `make babel-compile`; do not
  hand-edit `.mo` files.
- Storage paths are read from the app config; never hardcode `storage/` paths.
- Pinned dependencies live in `pyproject.toml`; do not upgrade packages without
  updating pins.
- Do not commit `storage/`, `.venv/`, `instance/`, `dist/`, `*.egg-info`.

## Testing / verification

There is no dedicated test suite in the repo.

Do not use any command that start app or change running app state: `make run`, `make flask-shell`, `flask db upgrade` or others.


## Notes

- App version is read from `pyrengine/__init__.py` (`__version__`).
- Flask CLI commands: `flask init-db` (custom), `flask db upgrade/migrate`.
