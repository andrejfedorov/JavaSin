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
        # ИЗМЕНЕНО: пропускаем вызовы конструкторов (new Demo() )
        before = lines[n-1][:pos].rstrip()
        if before.endswith('new'):
            continue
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
    for n, line in enumerate(lines, 1):
        for m in re.finditer(r'\((.*?)\)', line):
            params_str = m.group(1)
            start_pos = m.start(1)
            depth = 0
            current_start = 0
            for i, ch in enumerate(params_str + ','):
                if ch == '<':
                    depth += 1
                elif ch == '>':
                    depth -= 1
                elif ch == ',' and depth == 0:
                    param = params_str[current_start:i].strip()
                    if param:
                        name_match = re.search(r'([a-zA-Z_]\w*)\s*(?:\[\])?\s*$', param)
                        if name_match:
                            name = name_match.group(1)
                            pos = start_pos + current_start + name_match.start(1)
                            if not re.fullmatch(r'[a-z][a-zA-Z0-9]*', name):
                                errors.append((n, pos, repr(name), "имя параметра должно быть в lowerCamelCase"))
                    current_start = i + 1


def check_generic_naming(lines, errors):
    """Имя generic-параметра — одна заглавная буква (только в объявлениях)."""
    for n, line in enumerate(lines, 1):
        for m in re.finditer(r'<([^<>]*)>', line):
            before = line[:m.start()].rstrip()
            # Объявление, если перед '<' стоит class/interface/enum/record + имя
            is_class_decl = re.search(r'\b(?:class|interface|enum|record)\s+[A-Za-z_]\w*$', before) is not None
            # Или если перед '<' стоит имя метода, а после '>' идёт '('
            after = line[m.end():]
            is_method_decl = (
                re.search(r'\b[A-Za-z_]\w*\s*$', before) is not None
                and after.lstrip().startswith('(')
            )
            
            if not (is_class_decl or is_method_decl):
                continue
                
            inner = m.group(1)
            start = m.start(1)
            for gm in re.finditer(r'[A-Za-z_]\w*', inner):
                name = gm.group(0)
                pos = start + gm.start()
                if not re.fullmatch(r'[A-Z]', name):
                    errors.append((n, pos, repr(name), "имя generic-параметра должно быть одной заглавной буквой"))