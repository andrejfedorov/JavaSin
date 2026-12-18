import sys

from .probelv2 import (
    check_semicolon_before, check_comma_after, check_comma_before,
    check_trailing_whitespace, check_double_operator_spacing,
    check_single_operator_spacing, check_brace_spacing,
    check_keyword_paren_spacing, check_no_space_in_parens,
    check_tab_usage, check_ternary_spacing, check_semicolon_after_in_for
)
from .empty_linesv2 import (
    check_empty_lines, check_empty_line_after_brace,
    check_empty_line_before_class, check_no_empty_line_after_open_brace,
    check_no_empty_line_before_close_brace, check_empty_line_between_methods
)
from .namingv2 import (
    check_class_naming, check_interface_naming, check_enum_naming,
    check_method_naming, check_variable_naming, check_constant_naming,
    check_param_naming, check_generic_naming,
)
from .complexityv2 import check_complexity
from .maskingv2 import read_and_mask
from .directivesv2 import read_and_ignore


def find_symbol(filename):
    lines_ignore = read_and_ignore(filename)
    lines = read_and_mask(lines_ignore)
    errors = []

    # пробелы
    check_semicolon_before(lines, errors)
    check_semicolon_after_in_for(lines, errors)
    check_comma_after(lines, errors)
    check_comma_before(lines, errors)
    check_trailing_whitespace(lines, errors)
    check_double_operator_spacing(lines, errors)
    check_single_operator_spacing(lines, errors)
    check_brace_spacing(lines, errors)
    check_keyword_paren_spacing(lines, errors)
    check_no_space_in_parens(lines, errors)
    check_tab_usage(lines, errors)
    check_ternary_spacing(lines, errors)

    # пустые строки
    check_empty_lines(lines, errors)
    check_empty_line_after_brace(lines, errors)
    check_empty_line_before_class(lines, errors)
    check_no_empty_line_after_open_brace(lines, errors)
    check_no_empty_line_before_close_brace(lines, errors)
    check_empty_line_between_methods(lines, errors)

    # нейминг
    check_class_naming(lines, errors)
    check_interface_naming(lines, errors)
    check_enum_naming(lines, errors)
    check_method_naming(lines, errors)
    check_variable_naming(lines, errors)
    check_constant_naming(lines, errors)
    check_param_naming(lines, errors)
    check_generic_naming(lines, errors)


    check_complexity(lines, errors)

    return errors


if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "examples/Main.java"
    errors = find_symbol(filename)
    errors.sort(key=lambda x: x[0])
    for line_num, pos, sym, dis in errors:
        print(f"Строка {line_num}, Позиция {pos}: {sym}, {dis}")