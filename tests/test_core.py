from birch.core import extract, format_json


def test_format_json_sorts_keys():
    out = format_json('{"b": 1, "a": 2}')
    assert out == '{\n  "a": 2,\n  "b": 1\n}'


def test_extract_nested_path():
    assert extract('{"a": {"b": [10, 20]}}', "a.b.1") == 20
