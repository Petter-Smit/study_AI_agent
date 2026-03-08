from functions.get_file_content import get_file_content

def run_tests():
    long_string = get_file_content("calculator", "lorem.txt")
    if len(long_string) > 10000 and long_string.endswith("truncated at 10000 characters]"):
        print("Lorem test passes")
    print(get_file_content("calculator", "main.py"))
    print(get_file_content("calculator", "pkg/calculator.py"))
    print(get_file_content("calculator", "/bin/cat"))
    print(get_file_content("calculator", "pkg/does_not_exist.py"))

if __name__ == "__main__":
    run_tests()