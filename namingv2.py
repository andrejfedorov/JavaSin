import re


def _decls(lines, pattern):
    for n, line in enumerate(lines, 1):
        for m in re.finditer(pattern, line):
            yield n, m.start(1), m.group(1)


def check_class_naming(lines, errors):
    """Имя класса — UpperCamelCase."""
    for n, pos, name in _decls(lines, r'\bclass\s+([a-zA-Z_]\w*)'):
        if not re.fullmatch(r'[A-Z][a-zA-Z0-9]*', name):
            errors.append((n, pos, repr(name), "имя класса должно быть в UpperCamelCase"))


def check_interface_naming(lines, errors):
    """Имя интерфейса — UpperCamelCase и не начинается с 'I'."""
    for n, pos, name in _decls(lines, r'\binterface\s+([a-zA-Z_]\w*)'):
        if not re.fullmatch(r'[A-Z][a-zA-Z0-9]*', name):
            errors.append((n, pos, repr(name), "имя интерфейса должно быть в UpperCamelCase"))
        if name.startswith('I'):
            errors.append((n, pos, repr(name), "имя интерфейса не должно начинаться с 'I'"))


def check_enum_naming(lines, errors):
    """Имя enum — UpperCamelCase."""
    for n, pos, name in _decls(lines, r'\benum\s+([a-zA-Z_]\w*)'):
        if not re.fullmatch(r'[A-Z][a-zA-Z0-9]*', name):
            errors.append((n, pos, repr(name), "имя перечисления должно быть в UpperCamelCase"))


def check_method_naming(lines, errors):
    """Имя метода — lowerCamelCase."""
    pattern = r'\b(?:public|private|protected|static|final|abstract|synchronized|native|default|\s)*[A-Za-z_]\w*\s+([a-zA-Z_]\w*)\s*\('
    for n, pos, name in _decls(lines, pattern):
        if not re.fullmatch(r'[a-z][a-zA-Z0-9]*', name):
            errors.append((n, pos, repr(name), "имя метода должно быть в lowerCamelCase"))


def check_variable_naming(lines, errors):
    """Имя переменной/поля — lowerCamelCase (кроме констант)."""
    pattern = r'\b(?:public|private|protected|static|final|volatile|transient|\s)*[A-Za-z_]\w*(?:<[^>]*>)?(?:\[\])*\s+([a-zA-Z_]\w*)\s*(?:=|;|,)'
    for n, line in enumerate(lines, 1):
        if re.search(r'\bstatic\b.*\bfinal\b|\bfinal\b.*\bstatic\b', line):
            continue
        for m in re.finditer(pattern, line):
            name = m.group(1)
            if not re.fullmatch(r'[a-z][a-zA-Z0-9]*', name):
                errors.append((n, m.start(1), repr(name), "имя переменной должно быть в lowerCamelCase"))


def check_constant_naming(lines, errors):
    """Имя константы (static final) — UPPER_SNAKE_CASE."""
    pattern = r'\b(?:public|private|protected|static|final|\s)+[A-Za-z_]\w*(?:<[^>]*>)?(?:\[\])*\s+([a-zA-Z_]\w*)\s*(?:=|;)'
    for n, line in enumerate(lines, 1):
        if not re.search(r'\bstatic\b.*\bfinal\b|\bfinal\b.*\bstatic\b', line):
            continue
        for m in re.finditer(pattern, line):
            name = m.group(1)
            if not re.fullmatch(r'[A-Z][A-Z0-9_]*', name):
                errors.append((n, m.start(1), repr(name), "имя константы должно быть в UPPER_SNAKE_CASE"))


def check_param_naming(lines, errors):
    """Имя параметра — lowerCamelCase."""
    pattern = r'\(\s*[A-Za-z_]\w*(?:<[^>]*>)?(?:\[\])*\s+([a-zA-Z_]\w*)'
    for n, pos, name in _decls(lines, pattern):
        if not re.fullmatch(r'[a-z][a-zA-Z0-9]*', name):
            errors.append((n, pos, repr(name), "имя параметра должно быть в lowerCamelCase"))


def check_generic_naming(lines, errors):
    """Имя generic-параметра — одна заглавная буква."""
    for n, line in enumerate(lines, 1):
        for m in re.finditer(r'<([^<>]*)>', line):
            inner = m.group(1)
            start = m.start(1)
            for gm in re.finditer(r'[A-Za-z_]\w*', inner):
                name = gm.group(0)
                pos = start + gm.start()
                if not re.fullmatch(r'[A-Z]', name):
                    errors.append((n, pos, repr(name), "имя generic-параметра должно быть одной заглавной буквой"))