from dbdiff.differ import SchemaDiffer

def test_compare_identical():
    d = SchemaDiffer()
    s = {"tables": {"users": {"columns": [{"name": "id", "type": "INTEGER"}], "indexes": [], "foreign_keys": [], "primary_key": ["id"]}}}
    assert d.compare(s, s) == []

def test_detect_added_table():
    d = SchemaDiffer()
    a = {"tables": {}}
    b = {"tables": {"users": {"columns": [], "indexes": [], "foreign_keys": [], "primary_key": []}}}
    diffs = d.compare(a, b)
    assert any(x["type"] == "table_added" for x in diffs)

def test_detect_removed_column():
    d = SchemaDiffer()
    a = {"tables": {"t": {"columns": [{"name": "a", "type": "INT", "nullable": True, "default": None}, {"name": "b", "type": "INT", "nullable": True, "default": None}], "indexes": [], "foreign_keys": [], "primary_key": []}}}
    b = {"tables": {"t": {"columns": [{"name": "a", "type": "INT", "nullable": True, "default": None}], "indexes": [], "foreign_keys": [], "primary_key": []}}}
    diffs = d.compare(a, b)
    assert any(x["type"] == "column_removed" for x in diffs)
