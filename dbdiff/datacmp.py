from sqlalchemy import create_engine, text

class DataComparator:
    def compare(self, db_a: str, db_b: str, table: str) -> dict:
        eng_a = create_engine(db_a)
        eng_b = create_engine(db_b)
        with eng_a.connect() as conn:
            rows_a = [dict(r._mapping) for r in conn.execute(text(f"SELECT * FROM {table}"))]
        with eng_b.connect() as conn:
            rows_b = [dict(r._mapping) for r in conn.execute(text(f"SELECT * FROM {table}"))]
        set_a = {str(sorted(r.items())) for r in rows_a}
        set_b = {str(sorted(r.items())) for r in rows_b}
        return {
            "added": [r for r in rows_b if str(sorted(r.items())) not in set_a],
            "removed": [r for r in rows_a if str(sorted(r.items())) not in set_b],
            "common": len(rows_a) + len(rows_b) - len(set_a | set_b),
        }
