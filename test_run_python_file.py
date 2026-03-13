from functions.run_python_file import run_python_file

result = run_python_file("calculator", "main.py")
result_1 = run_python_file("calculator", "main.py", ["3 + 5"])
result_2 = run_python_file("calculator", "tests.py")
result_3 = run_python_file("calculator", "../main.py")
result_4 = run_python_file("calculator", "nonexistent.py")
result_5 = run_python_file("calculator", "lorem.txt")

print(result)
print(result_1)
print(result_2)
print(result_3)
print(result_4)
print(result_5)






