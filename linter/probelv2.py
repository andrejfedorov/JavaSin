def check_semicolon_before(lines, errors):
    """Перед ';' не должно быть пробельных символов."""
    for n, line in enumerate(lines, 1):
        for i in range(len(line) - 1):
            if line[i].isspace() and line[i + 1] == ';':
                errors.append((n, i, repr(line[i]), "перед ';' не должно быть пробельных символов"))


def check_comma_after(lines, errors):
    """После ',' должен стоять пробел."""
    for n, line in enumerate(lines, 1):
        for i in range(len(line) - 1):
            if line[i] == ',' and line[i + 1] != ' ':
                errors.append((n, i, repr(line[i]), "после ',' должен стоять пробел"))


def check_comma_before(lines, errors):
    """Перед ',' не должно быть пробелов."""
    for n, line in enumerate(lines, 1):
        for i in range(1, len(line)):
            if line[i] == ',' and line[i - 1] == ' ':
                errors.append((n, i - 1, "' '", "перед ',' не должно быть пробелов"))


def check_trailing_whitespace(lines, errors):
    """В конце строки не должно быть пробелов."""
    for n, line in enumerate(lines, 1):
        if line != line.rstrip():
            errors.append((n, len(line.rstrip()), repr(line[len(line.rstrip())]), "в конце не должно быть пробелов"))


def check_double_operator_spacing(lines, errors):
    """Вокруг == != >= <= && || += -= *= /= должны быть пробелы (не внутри >>= <<= >> <<)."""
    ops = {'==', '!=', '>=', '<=', '&&', '||', '+=', '-=', '*=', '/='}
    for n, line in enumerate(lines, 1):
        i = 0
        while i < len(line) - 1:
            pair = line[i:i+2]
            if pair in ops:
                if pair in ('>=', '<=') and i > 0 and line[i - 1] in '<>':
                    i += 1
                    continue
                left_ok = (i == 0) or (line[i - 1] == ' ')
                right_ok = (i + 2 >= len(line)) or (line[i + 2] == ' ')
                if not left_ok or not right_ok:
                    errors.append((n, i, repr(pair), f"вокруг '{pair}' должны быть пробелы"))
                i += 2
            else:
                i += 1


def check_single_operator_spacing(lines, errors):
    """Вокруг = + - * / % должны быть пробелы (кроме унарных и частей двухсимвольных)."""
    ops = set('=+-*/%')
    for n, line in enumerate(lines, 1):
        for i in range(len(line)):
            c = line[i]
            if c not in ops:
                continue
            left = line[i - 1] if i > 0 else ' '
            right = line[i + 1] if i + 1 < len(line) else ' '
            if c == '=' and (left in '=!<>+-*/%' or right == '='):
                continue
            if c == '+' and (left == '+' or right in '+='):
                continue
            if c == '-' and (left == '-' or right in '-='):
                continue
            if c == '*' and right == '=':
                continue
            if c == '/' and right in '=/':
                continue
            if c == '%' and right == '=':
                continue
            if c in '+-' and (left == ' ' or i == 0 or left in '(=,?:!') and right != ' ':
                continue
            if left != ' ' or right != ' ':
                errors.append((n, i, repr(c), f"вокруг '{c}' должны быть пробелы"))


def check_brace_spacing(lines, errors):
    """Перед '{' должен быть пробел (кроме начала строки и случая '{{')."""
    for n, line in enumerate(lines, 1):
        for i in range(1, len(line)):
            if line[i] == '{' and line[i - 1] not in ' {' and line[i - 1] != '\t':
                errors.append((n, i, "'{'", "перед '{' должен быть пробел"))


def check_keyword_paren_spacing(lines, errors):
    """После if/for/while/switch/catch должен быть пробел перед '('."""
    keywords = ('if', 'for', 'while', 'switch', 'catch')
    for n, line in enumerate(lines, 1):
        for kw in keywords:
            start = 0
            while True:
                idx = line.find(kw, start)
                if idx == -1:
                    break
                left_ok = (idx == 0) or (not (line[idx - 1].isalnum() or line[idx - 1] == '_'))
                rp = idx + len(kw)
                right_ok = (rp >= len(line)) or (not (line[rp].isalnum() or line[rp] == '_'))
                if left_ok and right_ok and rp < len(line) and line[rp] == '(':
                    errors.append((n, idx, repr(kw), f"после '{kw}' должен быть пробел перед '('"))
                start = idx + 1


def check_no_space_in_parens(lines, errors):
    """Внутри '(' ')' не должно быть пробелов (кроме пустых скобок)."""
    for n, line in enumerate(lines, 1):
        for i in range(len(line) - 1):
            if line[i] == '(' and line[i + 1] == ' ':
                if i + 2 < len(line) and line[i + 2] == ')':
                    continue
                errors.append((n, i + 1, "' '", "не должно быть пробела после '('"))
            if line[i] == ' ' and line[i + 1] == ')' and i > 0:
                if line[i - 1] == '(':
                    continue
                errors.append((n, i, "' '", "не должно быть пробела перед ')'"))


def check_tab_usage(lines, errors):
    """Не использовать табы для отступов."""
    for n, line in enumerate(lines, 1):
        for i, ch in enumerate(line):
            if ch == '\t':
                errors.append((n, i, "'\\t'", "используйте пробелы вместо табов"))
                break


def check_ternary_spacing(lines, errors):
    """Вокруг '?' и ':' в тернарном операторе должны быть пробелы."""
    for n, line in enumerate(lines, 1):
        stripped = line.lstrip()
        is_case = stripped.startswith('case ') or stripped.startswith('default:')
        for i, ch in enumerate(line):
            if ch == '?':
                if i + 1 < len(line) and line[i + 1] == '.':
                    continue
                left_ok = (i == 0) or (line[i - 1] == ' ')
                right_ok = (i + 1 >= len(line)) or (line[i + 1] == ' ')
                if not left_ok or not right_ok:
                    errors.append((n, i, "'?'", "вокруг '?' должны быть пробелы"))
            if ch == ':':
                if is_case:
                    continue
                before = line[:i]
                if before.count('for') > 0 and before.count('(') > before.count(')'):
                    continue
                left_ok = (i == 0) or (line[i - 1] == ' ')
                right_ok = (i + 1 >= len(line)) or (line[i + 1] == ' ')
                if not left_ok or not right_ok:
                    errors.append((n, i, "':'", "вокруг ':' должны быть пробелы"))


def check_semicolon_after_in_for(lines, errors):
    """После ';' в for(...) должен стоять пробел (кроме ';;' и ';)' )."""
    for n, line in enumerate(lines, 1):
        idx = 0
        while True:
            idx = line.find('for', idx)
            if idx == -1:
                break
            left_ok = (idx == 0) or (not (line[idx - 1].isalnum() or line[idx - 1] == '_'))
            rp_kw = idx + 3
            right_ok = (rp_kw >= len(line)) or (not (line[rp_kw].isalnum() or line[rp_kw] == '_'))
            if not (left_ok and right_ok):
                idx += 1
                continue
            lparen = line.find('(', rp_kw)
            if lparen == -1:
                idx += 1
                continue
            depth = 0
            rparen = -1
            for j in range(lparen, len(line)):
                if line[j] == '(':
                    depth += 1
                elif line[j] == ')':
                    depth -= 1
                    if depth == 0:
                        rparen = j
                        break
            if rparen == -1:
                idx += 1
                continue
            for j in range(lparen + 1, rparen):
                if line[j] == ';' and j + 1 < len(line) and line[j + 1] not in ' ;)':
                    errors.append((n, j, "';'", "после ';' в for должен стоять пробел"))
            idx += 1