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
    """После '}' должна быть пустая строка (если дальше идёт код, но не объявление метода)."""
    method_start = ('public ', 'private ', 'protected ', 'static ', 'void ',
                    'int ', 'String ', 'boolean ', 'double ', 'float ',
                    'long ', 'char ', 'byte ', 'short ')
    for n in range(len(lines) - 1):
        line = lines[n].rstrip()
        nxt = lines[n + 1].rstrip()
        if line.endswith('}') and nxt != "" and not nxt.startswith('}'):
            if nxt.lstrip().startswith(method_start) and '(' in nxt:
                continue
            errors.append((n + 1, len(line) - 1, "'}'", "после '}' должна быть пустая строка"))


def check_empty_line_before_class(lines, errors):
    """Перед объявлением класса должна быть пустая строка (если это не первая строка)."""
    for n, line in enumerate(lines):
        if n == 0:
            continue
        if line.lstrip().startswith('class ') or line.lstrip().startswith('public class ') \
           or line.lstrip().startswith('private class ') or line.lstrip().startswith('protected class ') \
           or line.lstrip().startswith('final class ') or line.lstrip().startswith('abstract class '):
            if lines[n - 1].strip() != "":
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
    """Между двумя методами должна быть ровно одна пустая строка."""
    method_start = ('public ', 'private ', 'protected ', 'static ', 'void ',
                    'int ', 'String ', 'boolean ', 'double ', 'float ',
                    'long ', 'char ', 'byte ', 'short ')
    for n in range(1, len(lines)):
        cur = lines[n].rstrip()
        if not (cur.lstrip().startswith(method_start) and '(' in cur):
            continue
        count = 0
        j = n - 1
        while j >= 0 and lines[j].strip() == "":
            count += 1
            j -= 1
        if j >= 0 and lines[j].rstrip().endswith('}') and count != 1:
            errors.append((n + 1, 0, "method", "между методами должна быть ровно одна пустая строка"))