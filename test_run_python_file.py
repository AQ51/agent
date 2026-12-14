from functions.run_python_file import run_python_file

print("--Testing calculator main.py:--")
print(run_python_file("calculator", "main.py"))

print("--Testing calculator main.py with input:--")
print(run_python_file("calculator", "main.py", ["3 + 5"]))

print("--Testing calculator tests:--")
print(run_python_file("calculator", "tests.py"))

print("--Testing outside working directory:--")
print(run_python_file("calculator", "../main.py"))

print("--Testing non-existent file:--")
print(run_python_file("calculator", "nonexistent.py"))

print("--Testing non .py file:--")
print(run_python_file("calculator", "lorem.txt"))
