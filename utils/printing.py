import shutil
import textwrap


def right(text: str):
    RESET = "\033[0m"
    GREEN = "\033[92m"
    width = shutil.get_terminal_size().columns
    start_col = width // 2
    max_line_width = width - start_col

    wrapped_lines = textwrap.wrap(text, width=max_line_width)
    indent = " " * start_col

    for line in wrapped_lines:
        print(f"{indent}{GREEN}{line}{RESET}")


def left(text: str):
    RESET = "\033[0m"
    BLUE = "\033[94m"
    print(f"{BLUE}{text}{RESET}")
