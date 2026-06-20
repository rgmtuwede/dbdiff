class SchemaDiffer:
    def compare(self, schema_a: dict, schema_b: dict) -> list:
        diffs = []
        tables_a = set(schema_a["tables"].keys())
        tables_b = set(schema_b["tables"].keys())

        # Added tables
        for t in sorted(tables_b - tables_a):
            diffs.append({"type": "table_added", "table": t, "details": schema_b["tables"][t]})

        # Removed tables
        for t in sorted(tables_a - tables_b):
            diffs.append({"type": "table_removed", "table": t})

        # Modified tables
        for t in sorted(tables_a & tables_b):
            diffs.extend(self._compare_tables(t, schema_a["tables"][t], schema_b["tables"][t]))

        return diffs

    def _compare_tables(self, name, table_a, table_b):
        diffs = []
        cols_a = {c["name"]: c for c in table_a["columns"]}
        cols_b = {c["name"]: c for c in table_b["columns"]}

        for col in sorted(set(cols_b) - set(cols_a)):
            diffs.append({"type": "column_added", "table": name, "column": col, "details": cols_b[col]})
        for col in sorted(set(cols_a) - set(cols_b)):
            diffs.append({"type": "column_removed", "table": name, "column": col})
        for col in sorted(set(cols_a) & set(cols_b)):
            if cols_a[col] != cols_b[col]:
                diffs.append({
                    "type": "column_modified", "table": name, "column": col,
                    "old": cols_a[col], "new": cols_b[col]
                })

        # Compare indexes
        idx_a = {i["name"]: i for i in table_a.get("indexes", [])}
        idx_b = {i["name"]: i for i in table_b.get("indexes", [])}
        for idx in sorted(set(idx_b) - set(idx_a)):
            diffs.append({"type": "index_added", "table": name, "index": idx, "details": idx_b[idx]})
        for idx in sorted(set(idx_a) - set(idx_b)):
            diffs.append({"type": "index_removed", "table": name, "index": idx})

        return diffs
