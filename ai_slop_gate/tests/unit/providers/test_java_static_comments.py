"""Commented-out Java must not be reported, and real findings must keep their line numbers."""

from ai_slop_gate.providers.static.java_static import StaticJavaProvider


def dangerous_lines(source):
    findings = StaticJavaProvider()._analyze_code(source, "A.java")
    return [f.evidence["line"] for f in findings if f.signal == "dangerous_function"]


def test_line_comment_is_ignored():
    assert dangerous_lines("class A {\n  // Runtime.getRuntime().exec(cmd)\n}\n") == []


def test_block_comment_is_ignored():
    assert dangerous_lines("class A {\n  /*\n   * Runtime.getRuntime().exec(cmd)\n   */\n}\n") == []


def test_real_call_after_block_comment_keeps_its_line_number():
    source = "class A {\n  /* one\n     two */\n  void f() {\n    Runtime.getRuntime().exec(cmd);\n  }\n}\n"
    assert dangerous_lines(source) == [5]


def test_url_in_a_string_does_not_hide_a_real_call():
    assert dangerous_lines('class A {\n  String u = "http://x"; Runtime.getRuntime().exec(u);\n}\n') == [2]
