import sqlite3

def insert_task(title, status = 0):

    connection = sqlite3.connect('tasks.db')
    cursor = connection.cursor()

    cursor.execute("INSERT INTO tasks (title, status) VALUES (?, ?)", (title, status))

    connection.commit()
    connection.close()

insert_task('Finish Homework', 0)

def show_tasks():

    connection = sqlite3.connect('tasks.db')
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()

    for row in rows:
        print(row)

    connection.close()

show_tasks()
