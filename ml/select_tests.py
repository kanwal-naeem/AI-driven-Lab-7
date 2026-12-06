
import sys
from pathlib import PurePosixPath


def select_tests(changed_files):
    test_files = []

    for file in changed_files:
        path = PurePosixPath(file.replace("\\", "/"))

        if path.parts and path.parts[0] == "app":
            module_name = path.stem
            test_file = f"tests/test_{module_name}.py"

            test_files.append(test_file)

    # Remove duplicates
    test_files = list(dict.fromkeys(test_files))

    if test_files:
        return "python -m pytest " + " ".join(test_files)

    return "python -m pytest"


if __name__ == "__main__":
    changed_files = sys.argv[1:]
    print(select_tests(changed_files))
