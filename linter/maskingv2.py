def mask_line(line, in_block_comment=False, in_text_block=False):
    """Заменяет содержимое "..." , '...' , // , /* */ и \"\"\" \"\"\" на X, сохраняя длину."""
    result = []
    i = 0
    while i < len(line):
        if in_text_block:
            if line[i:i+3] == '"""' and not _is_escaped(line, i):
                result.append('X'); result.append('X'); result.append('X')
                i += 3
                in_text_block = False
            else:
                result.append('X'); i += 1
        elif in_block_comment:
            if line[i:i+2] == '*/':
                result.append('X'); result.append('X')
                i += 2
                in_block_comment = False
            else:
                result.append('X'); i += 1
        else:
            if line[i:i+3] == '"""':
    # ищем закрывающие """ в этой же строке после открывающих
                close = line.find('"""', i + 3)
                if close != -1:
        # полноценный text block в одной строке — маскируем всё
                    while i <= close + 2:
                        result.append('X')
                        i += 1
        # in_text_block не трогаем — блок закрыт в этой же строке
                else:
        # неверное начало: маскируем три кавычки, но НЕ входим в text block
                    result.append('X'); result.append('X'); result.append('X')
                    i += 3
            elif line[i] == '"':
                result.append('X'); i += 1
                while i < len(line) and line[i] != '"':
                    if line[i] == '\\' and i + 1 < len(line):
                        result.append('X'); i += 1
                    result.append('X'); i += 1
                if i < len(line):
                    result.append('X'); i += 1
            elif line[i] == "'":
                result.append('X'); i += 1
                while i < len(line) and line[i] != "'":
                    if line[i] == '\\' and i + 1 < len(line):
                        result.append('X'); i += 1
                    result.append('X'); i += 1
                if i < len(line):
                    result.append('X'); i += 1
            elif line[i:i+2] == '//':
                while i < len(line):
                    result.append('X'); i += 1
            elif line[i:i+2] == '/*':
                result.append('X'); result.append('X')
                i += 2
                in_block_comment = True
            else:
                result.append(line[i]); i += 1
    return ''.join(result), in_block_comment, in_text_block


def _is_escaped(line, pos):
    n = 0
    j = pos - 1
    while j >= 0 and line[j] == '\\':
        n += 1
        j -= 1
    return n % 2 == 1


def read_and_mask(filename):
    """Читает файл, срезает \\r\\n, маскирует каждую строку. Возвращает список строк."""
    with open(filename, 'r', encoding='utf-8') as f:
        raw = f.readlines()
    in_block_comment = False
    in_text_block = False
    masked = []
    for line in raw:
        clean = line.rstrip('\r\n')
        m, in_block_comment, in_text_block = mask_line(clean, in_block_comment, in_text_block)
        masked.append(m)
    return masked