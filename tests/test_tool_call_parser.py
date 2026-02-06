from src.tool_call_parser import parse_tool_call


def test_parse_tool_call_returns_none_for_normal_text():
    assert parse_tool_call("Bonjour") is None


def test_parse_tool_call_parses_tool_and_args():
    text = """TOOL_CALL
tool: calculator
args:
  expression: "2 + 3 * 4"
"""
    call = parse_tool_call(text)
    assert call is not None
    assert call.tool == "calculator"
    assert call.args["expression"] == "2 + 3 * 4"


def test_parse_tool_call_requires_header_first_line():
    text = """hello
TOOL_CALL
tool: calculator
args:
  expression: 2+2
"""
    assert parse_tool_call(text) is None


def test_parse_tool_call_allows_unquoted_values():
    text = """TOOL_CALL
tool: file_reader
args:
  path: notes.txt
"""
    call = parse_tool_call(text)
    assert call is not None
    assert call.tool == "file_reader"
    assert call.args["path"] == "notes.txt"
