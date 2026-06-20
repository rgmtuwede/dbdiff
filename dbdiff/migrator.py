class MigrationGenerator:
    def generate(self, diffs: list) -> str:
        lines = ["-- Auto-generated migration", "-- Review before applying!", ""]

        for d in diffs:
            if d["type"] == "table_added":
                cols = []
                for c in d["details"]["columns"]:
                    nullable = "" if c["nullable"] else " NOT NULL"
                    default = f" DEFAULT {c['default']}" if c["default"] else ""
                    cols.append(f"  {c['name']} {c['type']}{nullable}{default}")
                pk = d["details"].get("primary_key", [])
                if pk:
                    cols.append(f"  PRIMARY KEY ({', '.join(pk)})")
                lines.append(f"CREATE TABLE {d['table']} (")
                lines.append(",\n".join(cols))
                lines.append(");\n")

            elif d["type"] == "table_removed":
                lines.append(f"DROP TABLE {d['table']};\n")

            elif d["type"] == "column_added":
                col = d["details"]
                nullable = "" if col["nullable"] else " NOT NULL"
                lines.append(f"ALTER TABLE {d['table']} ADD COLUMN {col['name']} {col['type']}{nullable};\n")

            elif d["type"] == "column_removed":
                lines.append(f"-- ALTER TABLE {d['table']} DROP COLUMN {d['column']};  (manual)\n")

            elif d["type"] == "column_modified":
                lines.append(f"-- Column {d['table']}.{d['column']} modified: {d['old']['type']} -> {d['new']['type']}  (manual)\n")

            elif d["type"] == "index_added":
                idx = d["details"]
                unique = "UNIQUE " if idx["unique"] else ""
                cols = ", ".join(idx["columns"])
                lines.append(f"CREATE {unique}INDEX {idx['name']} ON {d['table']} ({cols});\n")

            elif d["type"] == "index_removed":
                lines.append(f"DROP INDEX {d['index']};\n")

        return "\n".join(lines)
