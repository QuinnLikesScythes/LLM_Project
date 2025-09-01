import os
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file_content import write_file
from functions.run_python import run_python_file

def main():
    tests = [
        ["calculator", "main.py"], 
        ["calculator", "main.py", ["3 + 5"]], 
        ["calculator", "tests.py"],
        ["calculator", "../main.py"],
        ["calculator", "nonexistent.py"]
        ]
    
    for i in tests:
        if len(i) == 2:
            print(run_python_file(i[0], i[1]))
        elif len(i) == 3:
            print(run_python_file(i[0], i[1], i[2]))

if __name__ == "__main__":
    main()