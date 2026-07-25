from file_handler import save_tasks, read_tasks


def load_tasks():
    return read_tasks()


def add_task(task):

    tasks = read_tasks()

    tasks.append({

        "task": task,
        "completed": False

    })

    save_tasks(tasks)


def delete_task(index):

    tasks = read_tasks()

    tasks.pop(index)

    save_tasks(tasks)


def complete_task(index):

    tasks = read_tasks()

    tasks[index]["completed"] = True

    save_tasks(tasks)
