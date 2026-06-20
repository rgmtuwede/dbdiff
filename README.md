# DBDiff 🗄️

Compare database schemas and data — generate migration scripts automatically.

## Features
- Compare schemas between two databases (SQLite, PostgreSQL, MySQL)
- Detect added/removed/modified tables, columns, indexes
- Generate SQL migration scripts
- Data diff for specific tables
- Schema export to JSON/Markdown
- Dry-run mode
- Support for foreign keys and constraints

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```bash
dbdiff schema sqlite:///old.db sqlite:///new.db           # Schema diff
dbdiff data sqlite:///a.db sqlite:///b.db --table users   # Data diff
dbdiff migrate sqlite:///old.db sqlite:///new.db -o migration.sql
dbdiff export sqlite:///db.db --format markdown            # Export schema
dbdiff snapshot sqlite:///db.db --name "v1.0"             # Save snapshot
```

## License
MIT
