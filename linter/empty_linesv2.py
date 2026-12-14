def check_empty_lines(lines, errors):
    """Не более 2 пустых строк подряд."""
    count = 0
    for n, line in enumerate(lines, 1):
        if line.strip() == "":
            count += 1
            if count > 2:
                errors.append((n, 0, "''", "не более 2 пустых строк подряд"))
        else:
            count = 0


def check_empty_line_after_brace(lines, errors):
    """После '}' должна быть пустая строка, если дальше код того же уровня (кроме методов)."""
    method_start = ('public ', 'private ', 'protected ', 'static ', 'void ',
                    'int ', 'String ', 'boolean ', 'double ', 'float ',
                    'long ', 'char ', 'byte ', 'short ')
    for n in range(len(lines) - 1):
        line = lines[n].rstrip()
        nxt = lines[n + 1].rstrip()
        if not line.endswith('}'):
            continue
        if nxt == "" or nxt.startswith('}'):
            continue
        indent_close = len(line) - len(line.lstrip())
        indent_next = len(nxt) - len(nxt.lstrip())
        if indent_next != indent_close:
            continue
        # ИЗМЕНЕНО: метод того же уровня обрабатывает check_empty_line_between_methods
        if nxt.lstrip().startswith(method_start) and '(' in nxt:
            continue
        errors.append((n + 1, len(line) - 1, "'}'", "после '}' должна быть пустая строка"))


def check_empty_line_before_class(lines, errors):
    """Перед объявлением класса — пустая строка (если не первая строка и не сразу после '{')."""
    for n, line in enumerate(lines):
        if n == 0:
            continue
        stripped = line.lstrip()
        if not (stripped.startswith('class ') or stripped.startswith('public class ')
                or stripped.startswith('private class ') or stripped.startswith('protected class ')
                or stripped.startswith('final class ') or stripped.startswith('abstract class ')):
            continue
        prev = lines[n - 1].rstrip()
        if prev.strip() == "":
            continue
        # ИЗМЕНЕНО: не требуем пустую строку, если класс сразу после '{'
        if prev.endswith('{'):
            continue
        errors.append((n + 1, 0, "class", "перед объявлением класса должна быть пустая строка"))


def check_no_empty_line_after_open_brace(lines, errors):
    """Сразу после '{' не должно быть пустой строки."""
    for n in range(len(lines) - 1):
        if lines[n].rstrip().endswith('{') and lines[n + 1].strip() == "":
            errors.append((n + 2, 0, "''", "после '{' не должно быть пустой строки"))


def check_no_empty_line_before_close_brace(lines, errors):
    """Перед '}' не должно быть пустой строки."""
    for n in range(1, len(lines)):
        if lines[n].lstrip().startswith('}') and lines[n - 1].strip() == "":
            errors.append((n, 0, "''", "перед '}' не должно быть пустой строки"))


def check_empty_line_between_methods(lines, errors):
    """Между методами одного уровня — ровно одна пустая строка."""
    method_start = ('public ', 'private ', 'protected ', 'static ', 'void ',
                    'int ', 'String ', 'boolean ', 'double ', 'float ',
                    'long ', 'char ', 'byte ', 'short ')
    for n in range(1, len(lines)):
        cur = lines[n].rstrip()
        if not (cur.lstrip().startswith(method_start) and '(' in cur):
            continue
        # ИЗМЕНЕНО: учитываем отступ — метод и '}' должны быть на одном уровне
        indent_method = len(cur) - len(cur.lstrip())
        count = 0
        j = n - 1
        while j >= 0 and lines[j].strip() == "":
            count += 1
            j -= 1
        if j < 0:
            continue
        prev = lines[j].rstrip()
        if not prev.endswith('}'):
            continue
        indent_close = len(prev) - len(prev.lstrip())
        if indent_method != indent_close:
            continue
        if count != 1:
            errors.append((n + 1, 0, "method", "между методами должна быть ровно одна пустая строка"))