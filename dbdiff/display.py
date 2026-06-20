class Display:
    def __init__(self, console):
        self.console = console

    def show_diffs(self, diffs):
        for d in diffs:
            t = d["type"]
            if t == "table_added":
                self.console.print(f"  [green]+ TABLE {d['table']}[/]")
            elif t == "table_removed":
                self.console.print(f"  [red]- TABLE {d['table']}[/]")
            elif t == "column_added":
                self.console.print(f"  [green]+ {d['table']}.{d['column']} ({d['details']['type']})[/]")
            elif t == "column_removed":
                self.console.print(f"  [red]- {d['table']}.{d['column']}[/]")
            elif t == "column_modified":
                self.console.print(f"  [yellow]~ {d['table']}.{d['column']}: {d['old']['type']} -> {d['new']['type']}[/]")
            elif t == "index_added":
                self.console.print(f"  [green]+ INDEX {d['index']} ON {d['table']}[/]")
            elif t == "index_removed":
                self.console.print(f"  [red]- INDEX {d['index']} ON {d['table']}[/]")

    def show_schema_markdown(self, schema):
        for tname, tdata in schema["tables"].items():
            self.console.print(f"\n## {tname}\n")
            for col in tdata["columns"]:
                nullable = "?" if col["nullable"] else "!"
                self.console.print(f"  - {col['name']}: {col['type']} {nullable}")

    def show_data_diff(self, result):
        for row in result.get("added", []):
            self.console.print(f"  [green]+ {row}[/]")
        for row in result.get("removed", []):
            self.console.print(f"  [red]- {row}[/]")
