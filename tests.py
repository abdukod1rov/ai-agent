from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file



def test_get_file_info():
    calculator_result = get_files_info('calculator', '.')
    print(f"Result for current directory: \n{calculator_result}\n")

    pkg_result = get_files_info('calculator', 'pkg')
    print(f"Result for 'pkg' directory: \n{pkg_result}\n")


    bin_dir_result = get_files_info('calculator', '/bin')
    print(f"Result for '/bin' directory: \n{bin_dir_result}\n")

    sub_dir_result = get_files_info('calculator', '../')
    print(f"Result for '../' directory: {sub_dir_result}")


def test_get_file_content():
    main_file_result = get_file_content('calculator', 'main.py')
    print(f"Result for main.py: \n{main_file_result}")

    calculator_result = get_file_content('calculator', 'pkg/calculator.py')
    print(f"Result for pkg/calculator.py: \n{calculator_result}")

    cat_dir_result = get_file_content('calculator', '/bin/cat')
    print(f"Result for cat dir: \n{cat_dir_result}")

    does_not_exist_result = get_file_content('calculator', 'pkg/does_not_exist.py')
    print(f"Result for does_not_exist.py: \n{does_not_exist_result}")


def test_write_file_content():
    lorem_txt_result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(f"Result for lorem.txt write: \n{lorem_txt_result}")

    morelorem_txt_result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(f"Result for morelorem.txt write: \n{morelorem_txt_result}")

    not_allowed_dir_result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(f"Result for not_allowed dir: \n{not_allowed_dir_result}")



def test_run_file():
    main_py_result = run_python_file('calculator', 'main.py')
    print(f"Result for main.py: \n{main_py_result}\n")

    main_py_args = run_python_file('calculator', 'main.py', ['3 + 5'])
    print(f"Result for main.py args: \n{main_py_args}\n")

    tests_py = run_python_file('calculator', 'tests.py')
    print(f"Result for tests.py: \n{tests_py}\n")

    main_py_outside = run_python_file('calculator', '../main.py')
    print(f"Result for ../main.py: \n{main_py_outside}\n")

    nonexistent_py = run_python_file('calculator', 'nonexistent.py')
    print(f"Result for nonexistent.py: \n{nonexistent_py}\n")

    lorem_txt = run_python_file('calculator', 'lorem.txt')
    print(f"Result for lorem.txt: \n{lorem_txt}\n")


if __name__ == '__main__':
    test_run_file()