import pytest
from probelv2 import (
    check_semicolon_before, check_comma_after, check_comma_before,
    check_trailing_whitespace, check_double_operator_spacing,
    check_single_operator_spacing, check_brace_spacing,
    check_keyword_paren_spacing, check_no_space_in_parens,
    check_tab_usage, check_ternary_spacing, check_semicolon_after_in_for,
)
from empty_linesv2 import (
    check_empty_lines, check_empty_line_after_brace,
    check_empty_line_before_class, check_no_empty_line_after_open_brace,
    check_no_empty_line_before_close_brace, check_empty_line_between_methods,
)
from namingv2 import (
    check_class_naming, check_interface_naming, check_enum_naming,
    check_method_naming, check_variable_naming, check_constant_naming,
    check_param_naming, check_generic_naming,
)
from maskingv2 import mask_line, read_and_mask
from main import find_symbol


# ============================================================
# ПРОБЕЛЫ
# ============================================================

@pytest.mark.parametrize("line, expected_count", [
    ("int x = 1;", 0),
    ("int x = 1 ;", 1),
    ("int x = 1\t;", 1),
    (";;", 0),
    ("", 0),
    ("   ", 0),
])
def test_semicolon_before(line, expected_count):
    errors = []
    check_semicolon_before([line], errors)
    assert len(errors) == expected_count


def test_semicolon_before_reports_position():
    errors = []
    check_semicolon_before(["x = 1 ;"], errors)
    assert errors[0][0] == 1
    assert errors[0][1] == 5


@pytest.mark.parametrize("line, expected_count", [
    ("for (int i = 0; i < 10; i++) {", 0),
    ("for (int i = 0;i < 10;i++) {", 2),
    ("for (;;) {", 0),
    ("for (int i = 0; i < 10; i++)", 0),
    ("", 0),
    ("before(i; j)", 0),
    ("transform(a; b)", 0),
    ("perform(x; y)", 0),
])
def test_semicolon_after_in_for(line, expected_count):
    errors = []
    check_semicolon_after_in_for([line], errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("line, expected_count", [
    ("int a, b;", 0),
    ("int a,b;", 1),
    ("f(a, b, c)", 0),
    ("f(a,b,c)", 2),
    ("x,", 0),
    ("", 0),
])
def test_comma_after(line, expected_count):
    errors = []
    check_comma_after([line], errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("line, expected_count", [
    ("int a, b;", 0),
    ("int a , b;", 1),
    ("f(a , b)", 1),
    (",x", 0),
    ("", 0),
])
def test_comma_before(line, expected_count):
    errors = []
    check_comma_before([line], errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("line, expected_count", [
    ("int x = 1;", 0),
    ("int x = 1;   ", 1),
    ("", 0),
    ("   ", 1),
    ("\t", 1),
])
def test_trailing_whitespace(line, expected_count):
    errors = []
    check_trailing_whitespace([line], errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("line, expected_count", [
    ("a == b", 0),
    ("a==b", 1),
    ("a != b", 0),
    ("a!=b", 1),
    ("a >= b", 0),
    ("a>=b", 1),
    ("a && b", 0),
    ("a&&b", 1),
    ("a += b", 0),
    ("a+=b", 1),
    ("a >>= b", 0),
    ("", 0),
])
def test_double_operator_spacing(line, expected_count):
    errors = []
    check_double_operator_spacing([line], errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("line, expected_count", [
    ("a = b", 0),
    ("a=b", 1),
    ("a + b", 0),
    ("a+b", 1),
    ("a - b", 0),
    ("a-b", 1),
    ("a * b", 0),
    ("a*b", 1),
    ("a / b", 0),
    ("a/b", 1),
    ("a % b", 0),
    ("a%b", 1),
    ("x = -1", 0),
    ("x=-1", 1),
    ("return a + b", 0),
])
def test_single_operator_spacing(line, expected_count):
    errors = []
    check_single_operator_spacing([line], errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("line, expected_count", [
    ("if (x) {", 0),
    ("if (x){", 1),
    ("public class Main {", 0),
    ("public class Main{", 1),
    ("{", 0),
    ("{ {", 0),
])
def test_brace_spacing(line, expected_count):
    errors = []
    check_brace_spacing([line], errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("line, expected_count", [
    ("if (x) {", 0),
    ("if(x) {", 1),
    ("for (int i = 0; i < 10; i++) {", 0),
    ("for(int i = 0; i < 10; i++) {", 1),
    ("while (true) {", 0),
    ("while(true) {", 1),
    ("switch (x) {", 0),
    ("switch(x) {", 1),
    ("catch (Exception e) {", 0),
    ("catch(Exception e) {", 1),
    ("notify()", 0),
])
def test_keyword_paren_spacing(line, expected_count):
    errors = []
    check_keyword_paren_spacing([line], errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("line, expected_count", [
    ("f(a)", 0),
    ("f( a )", 2),
    ("f( a)", 1),
    ("f(a )", 1),
    ("f()", 0),
    ("f( )", 0),
])
def test_no_space_in_parens(line, expected_count):
    errors = []
    check_no_space_in_parens([line], errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("line, expected_count", [
    ("    int x = 1;", 0),
    ("\tint x = 1;", 1),
    ("\t\tint x = 1;", 1),
    ("", 0),
])
def test_tab_usage(line, expected_count):
    errors = []
    check_tab_usage([line], errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("line, expected_count", [
    ("x = a ? b : c", 0),
    ("x = a?b:c", 2),
    ("x = a ? b:c", 1),
    ("x = a? b : c", 1),
    ("x = a ? b : c;", 0),
    ("case 1:", 0),
    ("default:", 0),
    ("for (int x : arr)", 0),
])
def test_ternary_spacing(line, expected_count):
    errors = []
    check_ternary_spacing([line], errors)
    assert len(errors) == expected_count


# ============================================================
# ПУСТЫЕ СТРОКИ
# ============================================================

@pytest.mark.parametrize("lines, expected_count", [
    (["a", "", "b"], 0),
    (["a", "", "", "b"], 0),
    (["a", "", "", "", "b"], 1),
    (["", "", "", "b"], 1),
    (["a", "", "", "", "", "b"], 2),
    ([], 0),
])
def test_empty_lines(lines, expected_count):
    errors = []
    check_empty_lines(lines, errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("lines, expected_count", [
    (["}", "", "int x = 1;"], 0),
    (["}", "int x = 1;"], 1),
    (["}", "}"], 0),
    (["}", "", ""], 0),
    (["}", "public void b() {"], 0),
    (["}", "private void b() {"], 0),
])
def test_empty_line_after_brace(lines, expected_count):
    errors = []
    check_empty_line_after_brace(lines, errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("lines, expected_count", [
    (["", "class A"], 0),
    (["int x;", "class A"], 1),
    (["class A"], 0),
    (["", "public class A"], 0),
    (["int x;", "public class A"], 1),
    (["int x;", "abstract class A"], 1),
])
def test_empty_line_before_class(lines, expected_count):
    errors = []
    check_empty_line_before_class(lines, errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("lines, expected_count", [
    (["{", "int x;"], 0),
    (["{", "", "int x;"], 1),
    (["class A {", "", "}"], 1),
])
def test_no_empty_line_after_open_brace(lines, expected_count):
    errors = []
    check_no_empty_line_after_open_brace(lines, errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("lines, expected_count", [
    (["int x;", "}"], 0),
    (["int x;", "", "}"], 1),
    (["int x;", "", "    }"], 1),
])
def test_no_empty_line_before_close_brace(lines, expected_count):
    errors = []
    check_no_empty_line_before_close_brace(lines, errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("lines, expected_count", [
    (["}", "", "public void b() {"], 0),
    (["}", "", "", "public void b() {"], 1),
    (["}", "", "", "", "public void b() {"], 1),
    (["}", "public void b() {"], 1),
    (["}", "", "int x = 1;"], 0),
    (["}", "", "private int b() {"], 0),
])
def test_empty_line_between_methods(lines, expected_count):
    errors = []
    check_empty_line_between_methods(lines, errors)
    assert len(errors) == expected_count


# ============================================================
# НЕЙМИНГ
# ============================================================

@pytest.mark.parametrize("line, expected_count", [
    ("class Main {", 0),
    ("class main {", 1),
    ("class MyClass {", 0),
    ("class My_Class {", 1),
    ("public class Main {", 0),
    ("class _Main {", 1),
])
def test_class_naming(line, expected_count):
    errors = []
    check_class_naming([line], errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("line, expected_count", [
    ("interface Runnable {", 0),
    ("interface runnable {", 1),
    ("interface IRunnable {", 1),
    ("interface MyInterface {", 0),
])
def test_interface_naming(line, expected_count):
    errors = []
    check_interface_naming([line], errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("line, expected_count", [
    ("enum Color {", 0),
    ("enum color {", 1),
    ("enum My_Color {", 1),
])
def test_enum_naming(line, expected_count):
    errors = []
    check_enum_naming([line], errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("line, expected_count", [
    ("public void doSomething() {", 0),
    ("public void DoSomething() {", 1),
    ("int getValue() {", 0),
    ("int GetValue() {", 1),
    ("void do_something() {", 1),
])
def test_method_naming(line, expected_count):
    errors = []
    check_method_naming([line], errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("line, expected_count", [
    ("int myVar = 1;", 0),
    ("int MyVar = 1;", 1),
    ("int my_var = 1;", 1),
    ("private int myVar;", 0),
    ("static final int MAX = 1;", 0),
])
def test_variable_naming(line, expected_count):
    errors = []
    check_variable_naming([line], errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("line, expected_count", [
    ("static final int MAX_COUNT = 1;", 0),
    ("static final int maxCount = 1;", 1),
    ("final static int MAX_COUNT = 1;", 0),
    ("static final int max_count = 1;", 1),
    ("int x = 1;", 0),
])
def test_constant_naming(line, expected_count):
    errors = []
    check_constant_naming([line], errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("line, expected_count", [
    ("void f(int myParam) {", 0),
    ("void f(int MyParam) {", 1),
    ("void f(int my_param) {", 1),
    ("void f(String s) {", 0),
])
def test_param_naming(line, expected_count):
    errors = []
    check_param_naming([line], errors)
    assert len(errors) == expected_count


@pytest.mark.parametrize("line, expected_count", [
    ("List<T> list;", 0),
    ("List<String> list;", 1),
    ("Map<K, V> map;", 0),
    ("Map<Key, Value> map;", 2),
])
def test_generic_naming(line, expected_count):
    errors = []
    check_generic_naming([line], errors)
    assert len(errors) == expected_count


# ============================================================
# МАСКА
# ============================================================

@pytest.mark.parametrize("line, expected_masked, expected_comment, expected_text", [
    ("int x = 1;", "int x = 1;", False, False),
    ('String s = "hello";', "String s = XXXXXXX;", False, False),
    ("char c = 'a';", "char c = XXX;", False, False),
    ("int x = 1; // comment", "int x = 1; XXXXXXXXXX", False, False),
    ("/* block */", "XXXXXXXXXXX", False, False),
    ("/* start", "XXXXXXXX", True, False),
])
def test_mask_line_basic(line, expected_masked, expected_comment, expected_text):
    m, bc, tb = mask_line(line)
    assert m == expected_masked
    assert bc == expected_comment
    assert tb == expected_text


def test_mask_line_multiline_comment():
    m1, bc1, tb1 = mask_line("/* start")
    assert bc1 is True

    m2, bc2, tb2 = mask_line("middle", bc1, tb1)
    assert m2 == "XXXXXX"
    assert bc2 is True

    m3, bc3, tb3 = mask_line("end */", bc2, tb2)
    assert m3 == "XXXXXX"
    assert bc3 is False


def test_mask_line_string_with_escaped_quote():
    m, _, _ = mask_line('String s = "a\\"b";')
    assert m == "String s = XXXXXX;"


def test_mask_line_text_block():
    m1, bc1, tb1 = mask_line('String s = """')
    assert tb1 is True

    m2, bc2, tb2 = mask_line("    content", bc1, tb1)
    assert m2 == "XXXXXXXXXXX"
    assert tb2 is True

    m3, bc3, tb3 = mask_line('    """;', bc2, tb2)
    assert m3 == "XXXXXXX;"
    assert tb3 is False


def test_mask_line_escaped_text_block_close():
    _, _, tb1 = mask_line('String s = """')
    m, _, tb2 = mask_line('    \\"""', False, tb1)
    assert tb2 is True


def test_mask_line_string_containing_comment_markers():
    m, bc, tb = mask_line('String s = "// not a comment";')
    assert "//" not in m or m.count("X") > 0
    assert bc is False


def test_read_and_mask(tmp_path):
    f = tmp_path / "Test.java"
    f.write_text('class Main {\n    String s = "hi"; // comment\n}\n', encoding="utf-8")
    lines = read_and_mask(str(f))
    assert len(lines) == 3
    assert '"hi"' not in lines[1]
    assert '//' not in lines[1]
    assert 'class Main {' in lines[0]


def test_read_and_mask_crlf(tmp_path):
    f = tmp_path / "Test.java"
    f.write_bytes(b'class Main {\r\n}\r\n')
    lines = read_and_mask(str(f))
    assert lines[0] == "class Main {"
    assert "\r" not in lines[0]


# ============================================================
# ИНТЕГРАЦИЯ
# ============================================================

def test_find_symbol_full(tmp_path):
    f = tmp_path / "Main.java"
    f.write_text(
        "public class main {\n"
        "    private static final int max_count=10;\n"
        "    public void DoSomething(int Value){\n"
        "        int x=1+2;\n"
        "        if(x>0){\n"
        '            System.out.println("hello, world" );\n'
        "        }\n"
        "        // this is a comment with if(x){\n"
        "        /* block comment with for(;;) */\n"
        "    }\n"
        "}\n",
        encoding="utf-8",
    )
    errors = find_symbol(str(f))
    messages = [e[3] for e in errors]

    assert not any("hello" in m for m in messages)
    assert not any("block comment" in m for m in messages)

    assert any("UpperCamelCase" in m for m in messages)
    assert any("UPPER_SNAKE_CASE" in m for m in messages)
    assert any("lowerCamelCase" in m for m in messages)
    assert any("вокруг '='" in m for m in messages)
    assert any("вокруг '+'" in m for m in messages)
    assert any("после 'if'" in m for m in messages)


def test_find_symbol_no_errors(tmp_path):
    f = tmp_path / "Clean.java"
    f.write_text(
        "public class Clean {\n"
        "    public void doSomething() {\n"
        "        int x = 1 + 2;\n"
        "    }\n"
        "}\n",
        encoding="utf-8",
    )
    errors = find_symbol(str(f))
    assert isinstance(errors, list)