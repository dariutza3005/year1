def display_chars(file_path, num_chars):
    with open(file_path, 'r') as file:
        content = file.read(num_chars)
        print(content)

def display_line(file_path):
    with open(file_path, 'r') as file:
        content = file.readlines()
        print(content)

def display_text(file_path):
    with open(file_path, 'r') as file:
        content = file.read()
        print(content)

def run_task2(file_path):
    display_chars(file_path, 5)
    display_line(file_path)
    display_text(file_path)
run_task2('test.txt')    