import re

def check_complexity(lines, errors):
    """Цикломатическая сложность метода не должна превышать порог."""
    threshold = 10
    for n, line in enumerate(lines, 1):
        if not _is_method_decl(line):
            continue
        body = _method_body(lines, n)
        value = 1 + _count_branches(body)
        if value > threshold:
            name = _method_name(line)
            errors.append((n, 0, name, f"цикломатическая сложность {value} > {threshold}"))


def _is_method_decl(line):
    """Строка похожа на объявление метода: [модификаторы] Тип имя(."""
    if re.search(r'\b(?:new|return)\s+[A-Za-z_]\w*\s*\(', line):
        return False
    pattern = r'\b(?:public|private|protected|static|final|abstract|synchronized|native|default|\s)*[A-Za-z_]\w*\s+([a-zA-Z_]\w*)\s*\('
    return re.search(pattern, line) is not None

def _method_body(lines, start_n):
    """Возвращает строки тела метода, начиная со строки start_n (1-based)."""
    body = []
    depth = 0
    start = False
    for line in lines[start_n - 1:]:
        for i in line:
            if i == '{':
                depth += 1
                start = True
            elif i == '}':
                depth -= 1
        body.append(line)
        if start and depth == 0:
            break
    return body


def _count_branches(lines):
    """Считает ветвления в теле метода: if, for, while, case, catch, &&, ||, ?."""
    count = 0
    for line in lines:
        for i in ('if', 'for', 'while', 'case', 'catch'):
            count += len(re.findall(r'\b' + i + r'\b', line))
        count += line.count('&&')
        count += line.count('||')
        count += line.count('?')
    return count

def _method_name(line):
    """Имя метода из строки объявления."""
    pattern = r'\b(?:public|private|protected|static|final|abstract|synchronized|native|default|\s)*[A-Za-z_]\w*\s+([a-zA-Z_]\w*)\s*\('
    m = re.search(pattern, line)
    return repr(m.group(1))



