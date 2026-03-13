from functions.get_files_info import get_files_info

result_1 = get_files_info("calculator", ".")
print("Result for current directory:")
print(result_1)

result_2 = get_files_info("calculator", "pkg")
print("Result for current directory:")
print(result_2)

result_3 = get_files_info("calculator", "/bin")
print("Result for current directory:")
print(result_3)

result_4 = get_files_info("calculator", "../")
print("Result for current directory:")
print(result_4)




