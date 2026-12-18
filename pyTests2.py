import pytest

from linter.complexityv2 import check_complexity, _is_method_decl, _method_name
from linter.directivesv2 import directives, read_and_ignore
from linter.main import find_symbol
from linter.maskingv2 import mask_line


# ---------- directivesv2: directives ----------

def test_directives_off_returns_x_and_state():
    '''"// linter: off" → строка в X, состояние True.'''
    line, state = directives("// linter: off")
    assert line == "X" * len("// linter: off")
    assert state is True


def test_directives_on_outside_block_unchanged():
    '''"// linter: on" вне блока — строка не меняется, состояние False.'''
    line, state = directives("// linter: on")
    assert line == "// linter: on"
    assert state is False


def test_directives_off_with_spaces_recognized():
    '''"// linter: off" с пробелами вокруг — всё равно директива.'''
    line, state = directives("    // linter: off   ")
    assert line == "X" * len("    // linter: off   ")
    assert state is True


def test_directives_inline_not_recognized():
    '''Директива посреди строки с кодом не считается директивой.'''
    raw = "int a=b; // linter: off"
    line, state = directives(raw)
    assert line == raw
    assert state is False


def test_directives_block_masks_all_lines():
    '''Внутри блока (state=True) любая строка превращается в X.'''
    line, state = directives("int a=b;", in_block_ignore=True)
    assert line == "X" * len("int a=b;")
    assert state is True


def test_directives_on_turns_off_block():
    '''"// linter: on" внутри блока выключает его.'''
    line, state = directives("// linter: on", in_block_ignore=True)
    assert line == "X" * len("// linter: on")
    assert state is False


# ---------- directivesv2: read_and_ignore ----------

def test_read_and_ignore_masks_off_block(tmp_path):
    '''read_and_ignore: строки между off и on заменены на X, остальные — как есть.'''
    f = tmp_path / "Dir.java"
    f.write_text(
        "int x = 1;\n"
        "// linter: off\n"
        "int a=b;\n"
        "// linter: on\n"
        "int y = 2;\n",
        encoding="utf-8",
    )
    result = read_and_ignore(str(f))
    assert result[0] == "int x = 1;"
    assert result[2] == "X" * len("int a=b;")
    assert result[4] == "int y = 2;"


def test_read_and_ignore_off_until_eof(tmp_path):
    '''read_and_ignore: off без on — до конца файла X.'''
    f = tmp_path / "Dir2.java"
    f.write_text(
        "int x = 1;\n"
        "// linter: off\n"
        "int a=b;\n"
        "int c=d;\n",
        encoding="utf-8",
    )
    result = read_and_ignore(str(f))
    assert result[0] == "int x = 1;"
    assert result[2] == "X" * len("int a=b;")
    assert result[3] == "X" * len("int c=d;")


# ---------- интеграция: директивы в find_symbol ----------

def test_find_symbol_ignores_off_block(tmp_path):
    '''find_symbol: код между // linter: off и // linter: on не проверяется.'''
    f = tmp_path / "Dir3.java"
    f.write_text(
        "class Ok {\n"
        "    // linter: off\n"
        "    int a=b;\n"
        "    // linter: on\n"
        "    int c=d;\n"
        "}\n",
        encoding="utf-8",
    )
    errors = find_symbol(str(f))
    messages = [e[3] for e in errors]
    assert not any("a=b" in m for m in messages)
    assert any("вокруг '=' должны быть пробелы" in m for m in messages)


def test_find_symbol_inline_directive_not_recognized(tmp_path):
    '''find_symbol: "// linter: off" посреди строки с кодом не отключает проверку.'''
    f = tmp_path / "Dir4.java"
    f.write_text(
        "class Ok {\n"
        "    int a=b; // linter: off\n"
        "}\n",
        encoding="utf-8",
    )
    errors = find_symbol(str(f))
    messages = [e[3] for e in errors]
    assert any("вокруг '=' должны быть пробелы" in m for m in messages)


# ---------- complexityv2: check_complexity ----------

def test_complexity_simple_method_no_error():
    '''Метод без ветвлений — сложность 1, ошибки нет.'''
    errors = []
    check_complexity(["void foo() {", "    int x = 1;", "}"], errors)
    assert errors == []


def test_complexity_if_branch_counted():
    '''Один if — сложность 2, ошибки нет (порог 10).'''
    errors = []
    check_complexity(["void foo(int x) {", "    if (x > 0) { }", "}"], errors)
    assert errors == []


def test_complexity_above_threshold_reports_error():
    '''Метод с 10+ ветвлениями — ошибка.'''
    body = ["void foo(int x) {"]
    for i in range(10):
        body.append(f"    if (x > {i}) {{ }}")
    body.append("}")
    errors = []
    check_complexity(body, errors)
    assert len(errors) == 1
    assert "цикломатическая сложность" in errors[0][3]


def test_complexity_logical_operators_counted():
    '''&& и || тоже считаются ветвлениями.'''
    body = ["void foo(int x) {"]
    for i in range(10):
        body.append(f"    if (x > {i} && x < 100) {{ }}")
    body.append("}")
    errors = []
    check_complexity(body, errors)
    assert len(errors) == 1
    assert "цикломатическая сложность" in errors[0][3]


def test_complexity_masked_keyword_no_error():
    '''"if" внутри строки не считается ветвлением.'''
    lines = ["void foo() {", '    System.out.println("if for while");', "}"]
    masked = []
    bc = False
    tb = False
    for line in lines:
        m, bc, tb = mask_line(line, bc, tb)
        masked.append(m)
    errors = []
    check_complexity(masked, errors)
    assert errors == []


# ---------- complexityv2: _is_method_decl ----------

def test_is_method_decl_plain_void():
    '''"void foo(" — объявление метода.'''
    assert _is_method_decl("void foo() {") is True


def test_is_method_decl_with_modifiers():
    '''"public static void foo(" — объявление метода.'''
    assert _is_method_decl("public static void foo() {") is True


def test_is_method_decl_new_call_not_method():
    '''"return new Demo(" — не объявление метода.'''
    assert _is_method_decl("return new Demo();") is False


def test_is_method_decl_if_not_method():
    '''"if (x > 0)" — не объявление метода.'''
    assert _is_method_decl("if (x > 0) {") is False


# ---------- complexityv2: _method_name ----------

def test_method_name_extracts_name():
    '''_method_name возвращает имя метода в кавычках.'''
    assert _method_name("void foo() {") == "'foo'"


def test_method_name_with_modifiers():
    '''_method_name с модификаторами — имя всё равно извлекается.'''
    assert _method_name("public static void doWork() {") == "'doWork'"