def mask_line(line, in_block_comment=False, in_text_block=False):
    """Заменяет содержимое "..." , '...' , // , /* */ и \"\"\" \"\"\" на X, сохраняя длину."""
    result = []
    i = 0
    while i < len(line):
        if in_block_comment:
            if line[i:i+2] == '*/':
                result.append('X'); result.append('X')
                i += 2
                in_block_comment = False
            else:
                result.append('X'); i += 1
        else:
            if line[i:i+3] == '"""':
                close = line.find('"""', i + 3)
                if close != -1:
                    while i <= close + 2:
                        result.append('X')
                        i += 1
                else:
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




def read_and_mask(lines):
    """Маскирует каждую строку списка. Возвращает список строк."""
    in_block_comment = False
    in_text_block = False
    masked = []
    for line in lines:
        clean = line.rstrip('\r\n')
        m, in_block_comment, in_text_block = mask_line(clean, in_block_comment, in_text_block)
        masked.append(m)
    return masked