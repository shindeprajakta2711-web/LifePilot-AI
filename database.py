import sqlite3


DB_NAME = "tasks.db"



# Create table

def create_table():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        task TEXT,

        priority TEXT,

        status TEXT

    )
    """)


    conn.commit()

    conn.close()





# Add task

def add_task(task, priority):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO tasks(task, priority, status)
        VALUES(?,?,?)
        """,
        (
            task,
            priority,
            "Pending"
        )
    )


    conn.commit()

    conn.close()





# Get tasks

def get_tasks():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()


    cursor.execute(
        "SELECT * FROM tasks"
    )


    data = cursor.fetchall()


    conn.close()


    return data





# Update task status

def update_status(task_id, status):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()


    cursor.execute(
        """
        UPDATE tasks
        SET status=?
        WHERE id=?
        """,
        (
            status,
            task_id
        )
    )


    conn.commit()

    conn.close()





# Delete task

def delete_task(task_id):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()


    cursor.execute(
        """
        DELETE FROM tasks
        WHERE id=?
        """,
        (task_id,)
    )


    conn.commit()

    conn.close()