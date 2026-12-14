import pytest

from linter.probelv2 import (
    check_semicolon_before, check_comma_after, check_comma_before,
    check_trailing_whitespace, check_double_operator_spacing,
    check_single_operator_spacing, check_brace_spacing,
    check_keyword_paren_spacing, check_no_space_in_parens,
    check_tab_usage, check_ternary_spacing, check_semicolon_after_in_for,
)
from linter.empty_linesv2 import (
    check_empty_lines, check_empty_line_after_brace,
    check_empty_line_before_class, check_no_empty_line_after_open_brace,
    check_no_empty_line_before_close_brace, check_empty_line_between_methods,
)
from linter.namingv2 import (
    check_class_naming, check_interface_naming, check_enum_naming,
    check_method_naming, check_variable_naming, check_constant_naming,
    check_param_naming, check_generic_naming,
)
from linter.maskingv2 import mask_line
from linter.main import find_symbol


def _masked(line):
    '''Возвращает строку после mask_line (флаги не нужны).'''
    m, _, _ = mask_line(line)
    return m


# ---------- probelv2: check_semicolon_before ----------

def test_semicolon_before_space_reports_error():
    '''Пробел перед ";" — ошибка на позиции пробела.'''
    errors = []
    check_semicolon_before(["int x = 1 ;"], errors)
    assert errors == [(1, 9, "' '", "перед ';' не должно быть пробельных символов")]


def test_semicolon_before_masked_string_no_error():
    '''";" внутри строкового литерала не проверяется.'''
    errors = []
    check_semicolon_before([_masked('String s = "a ;";')], errors)
    assert errors == []


# ---------- probelv2: check_semicolon_after_in_for ----------

def test_semicolon_after_in_for_missing_spaces_reports_two_errors():
    '''Две ";" в for без пробела после — две ошибки.'''
    errors = []
    check_semicolon_after_in_for(["for (int i=0;i<10;i++)"], errors)
    assert errors == [
        (1, 12, "';'", "после ';' в for должен стоять пробел"),
        (1, 17, "';'", "после ';' в for должен стоять пробел"),
    ]


def test_semicolon_after_in_for_masked_string_no_error():
    '''for внутри строкового литерала не проверяется.'''
    errors = []
    check_semicolon_after_in_for([_masked('String s = "for (i=0;i<1;i++)";')], errors)
    assert errors == []


# ---------- probelv2: check_comma_after ----------

def test_comma_after_no_space_reports_error():
    '''"," без пробела после — ошибка.'''
    errors = []
    check_comma_after(["int a,b;"], errors)
    assert errors == [(1, 5, "','", "после ',' должен стоять пробел")]


def test_comma_after_masked_string_no_error():
    '''"," внутри строкового литерала не проверяется.'''
    errors = []
    check_comma_after([_masked('String s = "a,b";')], errors)
    assert errors == []


# ---------- probelv2: check_comma_before ----------

def test_comma_before_space_reports_error():
    '''Пробел перед "," — ошибка.'''
    errors = []
    check_comma_before(["int a , b;"], errors)
    assert errors == [(1, 5, "' '", "перед ',' не должно быть пробелов")]


def test_comma_before_masked_string_no_error():
    '''Пробел перед "," внутри строкового литерала не проверяется.'''
    errors = []
    check_comma_before([_masked('String s = "a ,b";')], errors)
    assert errors == []


# ---------- probelv2: check_trailing_whitespace ----------

def test_trailing_whitespace_reports_error():
    '''Пробелы в конце строки — ошибка на первом пробеле хвоста.'''
    errors = []
    check_trailing_whitespace(["int x = 1;   "], errors)
    assert errors == [(1, 10, "' '", "в конце не должно быть пробелов")]


def test_trailing_whitespace_in_masked_string_no_error():
    '''Хвостовые пробелы внутри строкового литерала не проверяются.'''
    errors = []
    check_trailing_whitespace([_masked('"int x = 1;   "')], errors)
    assert errors == []


# ---------- probelv2: check_double_operator_spacing ----------

def test_double_operator_spacing_no_spaces_reports_error():
    '''"==" без пробелов — ошибка.'''
    errors = []
    check_double_operator_spacing(["a==b"], errors)
    assert errors == [(1, 1, "'=='", "вокруг '==' должны быть пробелы")]


def test_double_operator_spacing_masked_string_no_error():
    '''"==" внутри строкового литерала не проверяется.'''
    errors = []
    check_double_operator_spacing([_masked('"a==b"')], errors)
    assert errors == []


# ---------- probelv2: check_single_operator_spacing ----------

def test_single_operator_spacing_no_spaces_reports_error():
    '''"=" без пробелов — ошибка.'''
    errors = []
    check_single_operator_spacing(["a=b"], errors)
    assert errors == [(1, 1, "'='", "вокруг '=' должны быть пробелы")]


def test_single_operator_spacing_compound_operator_no_error():
    '''Составные "-=" и "*=" не дают ложной ошибки на "=".'''
    for line in ("a -= b;", "a *= b;"):
        errors = []
        check_single_operator_spacing([line], errors)
        assert errors == [], line


def test_single_operator_spacing_masked_string_no_error():
    '''"=" внутри строкового литерала не проверяется.'''
    errors = []
    check_single_operator_spacing([_masked('"a=b"')], errors)
    assert errors == []


# ---------- probelv2: check_brace_spacing ----------

def test_brace_spacing_no_space_reports_error():
    '''"{" без пробела перед — ошибка.'''
    errors = []
    check_brace_spacing(["if(x){"], errors)
    assert errors == [(1, 5, "'{'", "перед '{' должен быть пробел")]


def test_brace_spacing_masked_block_comment_no_error():
    '''"{" внутри блочного комментария не проверяется.'''
    errors = []
    check_brace_spacing([_masked('/* if(x){ */')], errors)
    assert errors == []


# ---------- probelv2: check_keyword_paren_spacing ----------

def test_keyword_paren_spacing_no_space_reports_error():
    '''"if(" без пробела — ошибка.'''
    errors = []
    check_keyword_paren_spacing(["if(x)"], errors)
    assert errors == [(1, 0, "'if'", "после 'if' должен быть пробел перед '('")]


def test_keyword_paren_spacing_masked_string_no_error():
    '''"if(" внутри строкового литерала не проверяется.'''
    errors = []
    check_keyword_paren_spacing([_masked('"if(x)"')], errors)
    assert errors == []


# ---------- probelv2: check_no_space_in_parens ----------

def test_no_space_in_parens_reports_two_errors():
    '''Пробелы после "(" и перед ")" — две ошибки.'''
    errors = []
    check_no_space_in_parens(["f( a )"], errors)
    assert errors == [
        (1, 2, "' '", "не должно быть пробела после '('"),
        (1, 4, "' '", "не должно быть пробела перед ')'"),
    ]


def test_no_space_in_parens_masked_string_no_error():
    '''Пробелы в скобках внутри строкового литерала не проверяются.'''
    errors = []
    check_no_space_in_parens([_masked('"f( a )"')], errors)
    assert errors == []


# ---------- probelv2: check_tab_usage ----------

def test_tab_usage_reports_error():
    '''Таб в отступе — ошибка.'''
    errors = []
    check_tab_usage(["\tint x = 1;"], errors)
    assert errors == [(1, 0, "'\\t'", "используйте пробелы вместо табов")]


def test_tab_usage_masked_string_no_error():
    '''Таб внутри строкового литерала не проверяется.'''
    errors = []
    check_tab_usage([_masked('"\t"')], errors)
    assert errors == []


# ---------- probelv2: check_ternary_spacing ----------

def test_ternary_spacing_no_spaces_reports_two_errors():
    '''"?" и ":" без пробелов — две ошибки.'''
    errors = []
    check_ternary_spacing(["x = a?b:c"], errors)
    assert errors == [
        (1, 5, "'?'", "вокруг '?' должны быть пробелы"),
        (1, 7, "':'", "вокруг ':' должны быть пробелы"),
    ]


def test_ternary_spacing_masked_string_no_error():
    '''"?" и ":" внутри строкового литерала не проверяются.'''
    errors = []
    check_ternary_spacing([_masked('"a?b:c"')], errors)
    assert errors == []


# ---------- empty_linesv2: check_empty_lines ----------

def test_empty_lines_more_than_two_reports_error():
    '''Третья пустая строка подряд — ошибка.'''
    errors = []
    check_empty_lines(["a", "", "", "", "b"], errors)
    assert errors == [(4, 0, "''", "не более 2 пустых строк подряд")]


def test_empty_lines_comments_are_not_empty():
    '''Строки-комментарии не считаются пустыми.'''
    errors = []
    check_empty_lines(["// a", "// b", "// c"], errors)
    assert errors == []


# ---------- empty_linesv2: check_empty_line_after_brace ----------

def test_empty_line_after_brace_missing_reports_error():
    '''Нет пустой строки после "}" на том же уровне — ошибка.'''
    errors = []
    check_empty_line_after_brace(["}", "int x = 1;"], errors)
    assert errors == [(1, 0, "'}'", "после '}' должна быть пустая строка")]


def test_empty_line_after_brace_masked_comment_no_error():
    '''"}" внутри блочного комментария не проверяется.'''
    errors = []
    check_empty_line_after_brace([_masked("/* } */"), "int x = 1;"], errors)
    assert errors == []


def test_empty_line_after_brace_nested_levels_no_error():
    '''"}" внутреннего блока и следующий "}" внешнего — разные уровни, ошибки нет.'''
    errors = []
    check_empty_line_after_brace(["        }", "    }"], errors)
    assert errors == []


# ---------- empty_linesv2: check_empty_line_before_class ----------

def test_empty_line_before_class_missing_reports_error():
    '''Перед объявлением класса нужна пустая строка.'''
    errors = []
    check_empty_line_before_class(["int x;", "class A"], errors)
    assert errors == [(2, 0, "class", "перед объявлением класса должна быть пустая строка")]


def test_empty_line_before_class_masked_comment_no_error():
    '''"class" внутри блочного комментария не проверяется.'''
    errors = []
    check_empty_line_before_class(
        [_masked("/* int x; */"), _masked("/* class A */")], errors
    )
    assert errors == []


# ---------- empty_linesv2: check_no_empty_line_after_open_brace ----------

def test_no_empty_line_after_open_brace_reports_error():
    '''Пустая строка сразу после "{" — ошибка.'''
    errors = []
    check_no_empty_line_after_open_brace(["{", "", "int x;"], errors)
    assert errors == [(2, 0, "''", "после '{' не должно быть пустой строки")]


def test_no_empty_line_after_open_brace_masked_string_no_error():
    '''"{" внутри строкового литерала не проверяется.'''
    errors = []
    check_no_empty_line_after_open_brace(
        [_masked('"{"'), _masked('""'), _masked('"int x;"')], errors
    )
    assert errors == []


# ---------- empty_linesv2: check_no_empty_line_before_close_brace ----------

def test_no_empty_line_before_close_brace_reports_error():
    '''Пустая строка перед "}" — ошибка.'''
    errors = []
    check_no_empty_line_before_close_brace(["int x;", "", "}"], errors)
    assert errors == [(2, 0, "''", "перед '}' не должно быть пустой строки")]


def test_no_empty_line_before_close_brace_masked_string_no_error():
    '''"}" внутри строкового литерала не проверяется.'''
    errors = []
    check_no_empty_line_before_close_brace(
        [_masked('"int x;"'), _masked('""'), _masked('"}"')], errors
    )
    assert errors == []


# ---------- empty_linesv2: check_empty_line_between_methods ----------

def test_empty_line_between_methods_zero_reports_error():
    '''Ноль пустых строк между методами одного уровня — ошибка.'''
    errors = []
    check_empty_line_between_methods(["}", "public void b() {"], errors)
    assert errors == [(2, 0, "method", "между методами должна быть ровно одна пустая строка")]


def test_empty_line_between_methods_one_no_error():
    '''Ровно одна пустая строка между методами — ошибки нет.'''
    errors = []
    check_empty_line_between_methods(
        ["    }", "", "    public void b() {"], errors
    )
    assert errors == []


def test_empty_line_between_methods_masked_comment_no_error():
    '''Метод внутри блочного комментария не проверяется.'''
    errors = []
    check_empty_line_between_methods(
        [_masked("/* } */"), _masked("/* public void b() { */")], errors
    )
    assert errors == []


# ---------- namingv2: check_class_naming ----------

def test_class_naming_lowercase_reports_error():
    '''Имя класса в нижнем регистре — ошибка.'''
    errors = []
    check_class_naming(["class main {"], errors)
    assert errors == [(1, 6, "'main'", "имя класса должно быть в UpperCamelCase")]


def test_class_naming_masked_comment_no_error():
    '''"class" внутри комментария не проверяется.'''
    errors = []
    check_class_naming([_masked("// class bad_name")], errors)
    assert errors == []


# ---------- namingv2: check_interface_naming ----------

def test_interface_naming_starts_with_i_reports_error():
    '''Имя интерфейса, начинающееся с "I", — ошибка.'''
    errors = []
    check_interface_naming(["interface IRunnable {"], errors)
    assert errors == [(1, 10, "'IRunnable'", "имя интерфейса не должно начинаться с 'I'")]


def test_interface_naming_masked_string_no_error():
    '''"interface" внутри строкового литерала не проверяется.'''
    errors = []
    check_interface_naming([_masked('"interface bad_name"')], errors)
    assert errors == []


# ---------- namingv2: check_enum_naming ----------

def test_enum_naming_lowercase_reports_error():
    '''Имя перечисления в нижнем регистре — ошибка.'''
    errors = []
    check_enum_naming(["enum color {"], errors)
    assert errors == [(1, 5, "'color'", "имя перечисления должно быть в UpperCamelCase")]


def test_enum_naming_masked_comment_no_error():
    '''"enum" внутри блочного комментария не проверяется.'''
    errors = []
    check_enum_naming([_masked("/* enum bad_name */")], errors)
    assert errors == []


# ---------- namingv2: check_method_naming ----------

def test_method_naming_uppercase_reports_error():
    '''Имя метода с заглавной — ошибка.'''
    errors = []
    check_method_naming(["public void DoWork() {"], errors)
    assert errors == [(1, 12, "'DoWork'", "имя метода должно быть в lowerCamelCase")]


def test_method_naming_constructor_call_no_error():
    '''"new Demo()" — вызов конструктора, не объявление метода.'''
    errors = []
    check_method_naming(["return new Demo();"], errors)
    assert errors == []


def test_method_naming_masked_comment_no_error():
    '''"void bad_name()" внутри комментария не проверяется.'''
    errors = []
    check_method_naming([_masked("/* void bad_name() */")], errors)
    assert errors == []


# ---------- namingv2: check_variable_naming ----------

def test_variable_naming_uppercase_reports_error():
    '''Имя переменной с заглавной — ошибка.'''
    errors = []
    check_variable_naming(["int MyVar = 1;"], errors)
    assert errors == [(1, 4, "'MyVar'", "имя переменной должно быть в lowerCamelCase")]


def test_variable_naming_masked_string_no_error():
    '''"int BadVar" внутри строкового литерала не проверяется.'''
    errors = []
    check_variable_naming([_masked('"int BadVar = 1;"')], errors)
    assert errors == []


# ---------- namingv2: check_constant_naming ----------

def test_constant_naming_camelcase_reports_error():
    '''Имя константы в camelCase — ошибка.'''
    errors = []
    check_constant_naming(["static final int maxCount = 1;"], errors)
    assert errors == [(1, 17, "'maxCount'", "имя константы должно быть в UPPER_SNAKE_CASE")]


def test_constant_naming_masked_string_no_error():
    '''"static final int bad" внутри строкового литерала не проверяется.'''
    errors = []
    check_constant_naming([_masked('"static final int bad = 1;"')], errors)
    assert errors == []


# ---------- namingv2: check_param_naming ----------

def test_param_naming_second_param_bad_reports_error():
    '''Второй параметр с заглавной — ошибка (проверяются все параметры).'''
    errors = []
    check_param_naming(["void f(int first, int BadName) {"], errors)
    assert errors == [(1, 21, "'BadName'", "имя параметра должно быть в lowerCamelCase")]


def test_param_naming_masked_string_no_error():
    '''"void f(int BadParam)" внутри строкового литерала не проверяется.'''
    errors = []
    check_param_naming([_masked('"void f(int BadParam)"')], errors)
    assert errors == []


# ---------- namingv2: check_generic_naming ----------

def test_generic_naming_declaration_lowercase_reports_error():
    '''Generic-параметр в объявлении класса не одной заглавной — ошибка.'''
    errors = []
    check_generic_naming(["class Box<abc> {"], errors)
    assert errors == [(1, 10, "'abc'", "имя generic-параметра должно быть одной заглавной буквой")]


def test_generic_naming_masked_string_no_error():
    '''"class Box<abc>" внутри строкового литерала не проверяется.'''
    errors = []
    check_generic_naming([_masked('"class Box<abc>"')], errors)
    assert errors == []


# ---------- maskingv2: mask_line ----------

def test_mask_string_masks_contents():
    '''Содержимое строкового литерала заменяется на X, длина сохраняется.'''
    m, _, _ = mask_line('String s = "hello";')
    assert m == "String s = XXXXXXX;"


def test_mask_char_masks_contents():
    '''Содержимое char-литерала заменяется на X.'''
    m, _, _ = mask_line("char c = 'a';")
    assert m == "char c = XXX;"


def test_mask_line_comment_masks_to_eol():
    '''"// ..." маскируется до конца строки.'''
    m, _, _ = mask_line("int x = 1; // text")
    assert m == "int x = 1; XXXXXXX"


def test_mask_block_comment_spans_lines():
    '''"/* ..." включает режим блочного комментария, "*/" выключает.'''
    m, bc, tb = mask_line("/* start")
    assert (m, bc, tb) == ("XXXXXXXX", True, False)
    m2, bc2, tb2 = mask_line("more */", bc, tb)
    assert (m2, bc2, tb2) == ("XXXXXXX", False, False)


def test_mask_text_block_single_line():
    '''Однострочный text block маскируется целиком.'''
    m, bc, tb = mask_line('"""text"""')
    assert (m, bc, tb) == ("XXXXXXXXXX", False, False)


def test_mask_bad_text_block_does_not_enter_state():
    '''Незакрытый text block не включает режим маскирования.'''
    m, bc, tb = mask_line('String s = """')
    assert (m, bc, tb) == ("String s = XXX", False, False)


def test_mask_string_inside_comment():
    '''Строковый литерал внутри "//" маскируется как часть комментария.'''
    m, _, _ = mask_line('// "hello"')
    assert m == "XXXXXXXXXX"


def test_mask_comment_inside_string():
    '''"//" внутри строкового литерала не начинает комментарий.'''
    m, _, _ = mask_line('"// not a comment"')
    assert m == "XXXXXXXXXXXXXXXXXX"


def test_mask_multiline_comment_with_string():
    '''Строковый литерал внутри многострочного комментария маскируется.'''
    m, bc, tb = mask_line('/* "hello"')
    assert m == "XXXXXXXXXX"
    m2, bc2, tb2 = mask_line('"world" */', bc, tb)
    assert m2 == "XXXXXXXXXX"
    assert bc2 is False


@pytest.mark.parametrize("line", ['"a \\" b"', "'\\''", '"\\\\"'])
def test_mask_escaped_quotes_and_backslash(line):
    '''Экранированные кавычки и бэкслеш не закрывают литерал раньше времени.'''
    m, _, _ = mask_line(line)
    assert len(m) == len(line)
    assert m.count('"') <= 1 and m.count("'") <= 1


# ---------- main: find_symbol (интеграция) ----------

def test_find_symbol_integration(tmp_path):
    '''find_symbol: файл с нарушениями → корректный формат и ожидаемые сообщения.'''
    f = tmp_path / "TestMain.java"
    f.write_text(
        "public class main {\n"
        "    void DoWork() {\n"
        "        int x=1;\n"
        "    }\n"
        "}\n",
        encoding="utf-8",
    )
    errors = find_symbol(str(f))
    assert len(errors) > 0
    for err in errors:
        assert len(err) == 4
        assert isinstance(err[0], int)
        assert isinstance(err[1], int)
        assert isinstance(err[2], str)
        assert isinstance(err[3], str)
    messages = [e[3] for e in errors]
    assert "имя класса должно быть в UpperCamelCase" in messages
    assert "имя метода должно быть в lowerCamelCase" in messages
    assert "вокруг '=' должны быть пробелы" in messages


def test_find_symbol_clean_file_no_errors(tmp_path):
    '''find_symbol: корректный файл → пустой список ошибок.'''
    f = tmp_path / "Clean.java"
    f.write_text(
        "public class Clean {\n"
        "    public void doWork() {\n"
        "        int x = 1;\n"
        "    }\n"
        "}\n",
        encoding="utf-8",
    )
    errors = find_symbol(str(f))
    assert errors == []


def test_find_symbol_uses_given_path(tmp_path):
    '''find_symbol: проверяется переданный путь, а не дефолтный.'''
    f = tmp_path / "PathTest.java"
    f.write_text("class bad_class {}", encoding="utf-8")
    errors = find_symbol(str(f))
    messages = [e[3] for e in errors]
    assert "имя класса должно быть в UpperCamelCase" in messages


def test_find_symbol_missing_file_raises():
    '''find_symbol: несуществующий файл → FileNotFoundError.'''
    with pytest.raises(FileNotFoundError):
        find_symbol("nonexistent_file.java")


# ---------- интеграция: все правила сразу ----------

def test_all_rules_in_one_file(tmp_path):
    '''Один файл со всеми нарушениями → все ожидаемые сообщения, маска не течёт.'''
    f = tmp_path / "Full.java"
    f.write_text(
        "public class main {\n"
        "    private static final int Max_Count=10;\n"
        "    public void DoWork(int Param){\n"
        "        int x=1+2;\n"
        "        if(x>0){\n"
        '            System.out.println("a=b");\n'
        "            // class bad {}\n"
        "        }\n"
        "    }\n"
        "}\n",
        encoding="utf-8",
    )
    errors = find_symbol(str(f))
    messages = [e[3] for e in errors]

    assert "имя класса должно быть в UpperCamelCase" in messages
    assert "имя константы должно быть в UPPER_SNAKE_CASE" in messages
    assert "имя метода должно быть в lowerCamelCase" in messages
    assert "имя параметра должно быть в lowerCamelCase" in messages
    assert "вокруг '=' должны быть пробелы" in messages
    assert "вокруг '+' должны быть пробелы" in messages
    assert "после 'if' должен быть пробел перед '('" in messages
    assert "перед '{' должен быть пробел" in messages

    assert not any("a=b" in m for m in messages)
    assert not any("bad" in m for m in messages)