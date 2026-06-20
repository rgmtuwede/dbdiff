from sqlalchemy import create_engine, inspect

class SchemaInspector:
    def get_schema(self, db_url: str) -> dict:
        engine = create_engine(db_url)
        inspector = inspect(engine)
        schema = {"tables": {}}

        for table_name in inspector.get_table_names():
            columns = []
            for col in inspector.get_columns(table_name):
                columns.append({
                    "name": col["name"],
                    "type": str(col["type"]),
                    "nullable": col.get("nullable", True),
                    "default": str(col.get("default")) if col.get("default") else None,
                })

            indexes = []
            for idx in inspector.get_indexes(table_name):
                indexes.append({
                    "name": idx["name"],
                    "columns": idx["columns"],
                    "unique": idx.get("unique", False),
                })

            fks = []
            for fk in inspector.get_foreign_keys(table_name):
                fks.append({
                    "name": fk.get("name"),
                    "constrained_columns": fk["constrained_columns"],
                    "referred_table": fk["referred_table"],
                    "referred_columns": fk["referred_columns"],
                })

            pk = inspector.get_pk_constraint(table_name)

            schema["tables"][table_name] = {
                "columns": columns,
                "indexes": indexes,
                "foreign_keys": fks,
                "primary_key": pk.get("constrained_columns", []),
            }

        return schema
