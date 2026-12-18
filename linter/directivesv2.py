def directives(line, in_block_ignore=False):
    result = []
    i = 0
    while i < len(line):
        if in_block_ignore:
            if line.strip() == '// linter: on':
                while i < len(line):
                    result.append('X')
                    i += 1
                in_block_ignore = False
            else:
                while i < len(line):
                    result.append('X')
                    i += 1
        else:
            if line.strip() == '// linter: off':
                while i < len(line):
                    result.append('X')
                    i += 1
                in_block_ignore = True
            else:
                result.append(line[i])
                i += 1
    return ''.join(result), in_block_ignore


def read_and_ignore(filename):
    """Читает файл и определяет, какие строки игнорировать."""
    with open(filename, 'r', encoding='utf-8') as f:
        raw = f.readlines()
    in_ignore_block = False
    ignored = []
    for line in raw:
        clean = line.rstrip('\r\n')
        m, in_ignore_block = directives(clean, in_ignore_block)
        ignored.append(m)
    return ignored