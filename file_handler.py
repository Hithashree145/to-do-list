import json

FILE_NAME = "tasks.json"


def save_tasks(tasks):

    with open(FILE_NAME, "w") as file:

        json.dump(tasks, file, indent=4)


def read_tasks():

    try:

        with open(FILE_NAME, "r") as file:

            return json.load(file)

    except:

        return []
