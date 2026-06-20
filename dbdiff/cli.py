import click
from dbdiff.schema import SchemaInspector
from dbdiff.differ import SchemaDiffer
from dbdiff.migrator import MigrationGenerator
from dbdiff.display import Display
from rich.console import Console

console = Console()
display = Display(console)

@click.group()
def cli():
    """DBDiff - Database schema comparison tool"""
    pass

@cli.command()
@click.argument("db_a")
@click.argument("db_b")
def schema(db_a, db_b):
    """Compare schemas of two databases"""
    inspector = SchemaInspector()
    differ = SchemaDiffer()
    schema_a = inspector.get_schema(db_a)
    schema_b = inspector.get_schema(db_b)
    diffs = differ.compare(schema_a, schema_b)
    if not diffs:
        console.print("[green]\u2705 Schemas are identical[/]")
    else:
        display.show_diffs(diffs)

@cli.command()
@click.argument("db_a")
@click.argument("db_b")
@click.option("--table", "-t", required=True, help="Table to compare")
def data(db_a, db_b, table):
    """Compare data in a specific table"""
    from dbdiff.datacmp import DataComparator
    cmp = DataComparator()
    result = cmp.compare(db_a, db_b, table)
    display.show_data_diff(result)

@cli.command()
@click.argument("db_a")
@click.argument("db_b")
@click.option("-o", "--output", default="migration.sql")
def migrate(db_a, db_b, output):
    """Generate migration SQL"""
    inspector = SchemaInspector()
    differ = SchemaDiffer()
    gen = MigrationGenerator()
    schema_a = inspector.get_schema(db_a)
    schema_b = inspector.get_schema(db_b)
    diffs = differ.compare(schema_a, schema_b)
    sql = gen.generate(diffs)
    from pathlib import Path
    Path(output).write_text(sql)
    console.print(f"[green]\u2705 Migration written to {output}[/]")

@cli.command()
@click.argument("db_url")
@click.option("--format", "fmt", type=click.Choice(["json","markdown"]), default="json")
def export(db_url, fmt):
    """Export database schema"""
    inspector = SchemaInspector()
    schema = inspector.get_schema(db_url)
    if fmt == "json":
        import json
        console.print_json(json.dumps(schema, indent=2, default=str))
    else:
        display.show_schema_markdown(schema)

if __name__ == "__main__":
    cli()
