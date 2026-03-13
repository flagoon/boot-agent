from functions.get_file_content import get_file_content

result = get_file_content("calculator", "lorem.txt")

print(result)

result_2 = get_file_content("calculator", "main.py")
print(result_2)
resutl_3 = get_file_content("calculator", "pkg/calculator.py")
print(resutl_3)
result_4 = get_file_content("calculator", "/bin/cat") 
print(result_4)
result_5 = get_file_content("calculator", "pkg/does_not_exist.py") 
print(result_5)
