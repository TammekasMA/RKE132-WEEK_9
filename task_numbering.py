def number_the_tasks(file_path):
    data_from_file = []
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            text = line.strip()
            if text:  # skip empty lines
                data_from_file.append(text)

    numbered_todo_list = []
    number = 1

    for element in data_from_file:
        numbered_line = f"{number}. {element}"
        numbered_todo_list.append(numbered_line)
        number += 1 #number = number + 1

    with open(file_path, 'w', encoding='utf-8') as file:
        for task in numbered_todo_list:
            file.write(task + "\n")

    print(numbered_todo_list)

number_the_tasks(r"data\todo.txt")
