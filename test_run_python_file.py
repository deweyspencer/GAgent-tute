from functions.run_python_file import run_python_file


def test_run_python_file(base_dir, python_file, args=None):
    results = run_python_file(base_dir, python_file, args)
    print(results)

test_run_python_file("calculator", "main.py")
test_run_python_file("calculator", "main.py", ["3 + 5"])
test_run_python_file("calculator", "tests.py")
test_run_python_file("calculator", "../main.py")
test_run_python_file("calculator", "nonexistent.py")
test_run_python_file("calculator", "lorem.txt")
