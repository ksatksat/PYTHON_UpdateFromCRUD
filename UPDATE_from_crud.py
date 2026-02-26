'''
SQLite is a lightweight, self-contained, serverless database engine that 
stores data in a single file on your computer's hard drive. It uses SQL 
(Structured Query Language) for interacting with the database, but it 
doesn't require a separate database server to run. Instead, SQLite is 
embedded directly into the application that uses it. This makes it a 
popular choice for applications where a small, fast, and easy-to-use 
database is needed, such as in web browsers, operating systems, and mobile phones. 
Here's a more detailed look at SQLite:
Embedded Database:
SQLite is an embedded database, meaning it's not a separate server like 
traditional databases. It's integrated directly into the application 
that uses it, allowing the application to directly access and manipulate the database file. 
Single File Storage:
SQLite stores the entire database in a single file, making it easy to deploy and manage. 
No Server Required:
Unlike many database systems, SQLite doesn't need a separate server 
process to run. The database is accessed directly by the application, 
which can be a significant advantage in terms of simplicity and resource usage. 
Cross-Platform:
SQLite is a cross-platform database, meaning it can run on a variety 
of operating systems, including Windows, macOS, Linux, Android, and iOS. 
SQL-Based:
SQLite uses the SQL language for querying and manipulating data, 
making it familiar to developers who are already using SQL in other database systems. 
Wide Use:
SQLite is the most widely deployed database engine, being used 
in numerous applications and systems, including web browsers, 
operating systems, and mobile phones. 
'''

import sqlite3  # import the SQLite library to work with .db files

DB_PATH = 'example.db'  # path to the SQLite database file

def init_db():
    """
    Create the users table if it doesn't already exist.
    """
    # open a connection to the database (creates the file if needed)
    conn = sqlite3.connect(DB_PATH)
    # get a cursor object for executing SQL commands
    cursor = conn.cursor()
    # execute a CREATE TABLE statement; IF NOT EXISTS means “only create if absent”
    '''
    …everything between the Python triple-quotes is just a single string. 
    The Python interpreter doesn’t look inside that string for comments 
    or SQL syntax; it simply hands the whole text (including the -- … bits) over to SQLite.

    Once SQLite receives it, its SQL parser sees each -- and treats the 
    rest of that line as a comment, stripping it out before execution. In other words:

    Python side:

    The triple-quotes defines a multi-line string literal.

    Python doesn’t “skip” or interpret --; it all lives inside the string.

    SQLite side:

    In SQL, -- starts a comment that runs to the end of the line.

    SQLite’s parser will ignore everything from -- through the line break.

    So yes—those -- auto-incrementing ID, -- non-null name, etc., are SQL 
    comments, and SQLite will skip over them when creating the table.
    '''
    # -- auto-incrementing ID ==== THIS IS SINGLE LINE COMMENT IN SQLite
    # /*and this is multi-line comment in SQLite*/ 
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id    INTEGER PRIMARY KEY AUTOINCREMENT,  -- auto-incrementing ID
            name  TEXT NOT NULL,                     -- non-null name
            email TEXT NOT NULL                      -- non-null email
        );
    ''')
    # commit the change so it’s saved to disk
    conn.commit()
    # close the connection
    conn.close()

def create_user(name: str, email: str) -> int:
    """
    Insert a new user into the table.
    Returns the new user's auto-generated ID.
    """
    conn = sqlite3.connect(DB_PATH)  # open DB connection
    cursor = conn.cursor()           # get cursor
    # execute INSERT, using placeholders (?) to avoid SQL injection
    cursor.execute(
        'INSERT INTO users (name, email) VALUES (?, ?);',
        (name, email)                # tuple of values to insert
    )
    conn.commit()                    # save changes
    new_id = cursor.lastrowid        # fetch the auto-assigned ID
    conn.close()                     # close
    return new_id                    # return the new ID

def update_user(user_id: int, new_name: str, new_email: str) -> bool:
    """
    Update an existing user's name and email.
    Returns True if a row was actually updated, False otherwise.
    """
    conn = sqlite3.connect(DB_PATH)  # open DB
    cursor = conn.cursor()           # get cursor
    # run the UPDATE statement
    cursor.execute(
        'UPDATE users SET name = ?, email = ? WHERE id = ?;',
        (new_name, new_email, user_id)
    )
    conn.commit()                    # save
    rows_affected = cursor.rowcount  # number of rows changed
    conn.close()                     # close
    return rows_affected > 0         # True if any row was updated

def get_all_users() -> list:
    """
    Fetch all users from the database and return as a list of tuples.
    Each tuple is (id, name, email).
    """
    conn = sqlite3.connect(DB_PATH)  # open DB
    cursor = conn.cursor()           # get cursor
    # execute a SELECT to get id, name, email
    cursor.execute('SELECT id, name, email FROM users;')
    users = cursor.fetchall()        # fetch all results
    conn.close()                     # close
    return users                     # return list of tuples

def main():
    """
    Main CLI loop: initializes the DB, then lets you
    create, list, or update users until you choose to exit.
    """
    init_db()  # ensure the table exists before any operations

    while True:
        # print the menu
        print("\nWhat would you like to do?")
        print("1) Create a new user")
        print("2) Update an existing user")
        print("3) List all users")
        print("4) Exit")

        choice = input("Enter choice (1-4): ").strip()  # read user choice

        if choice == '1':
            # prompt for new user's name and email
            name = input("Enter name: ").strip()
            email = input("Enter email: ").strip()
            # call create_user and capture the new ID
            user_id = create_user(name, email)
            print(f"✅ Created user with ID {user_id}")

        elif choice == '2':
            # prompt for the ID to update
            raw_id = input("Enter the ID of the user to update: ").strip()
            if not raw_id.isdigit():
                print("❌ Invalid ID. Please enter a number.")
                continue
            user_id = int(raw_id)
            # prompt for new name/email
            new_name = input("Enter new name: ").strip()
            new_email = input("Enter new email: ").strip()
            # attempt the update
            success = update_user(user_id, new_name, new_email)
            if success:
                print(f"✅ User {user_id} updated successfully.")
            else:
                print(f"❌ No user found with ID {user_id}.")

        elif choice == '3':
            # list all users so you can see current state
            users = get_all_users()
            if users:
                print("\nCurrent users:")
                for uid, uname, uemail in users:
                    print(f" - ID {uid}: {uname} <{uemail}>")
            else:
                print("No users in database yet.")

        elif choice == '4':
            # exit the loop and end the script
            print("Goodbye!")
            break

        else:
            # handle invalid menu choices
            print("❌ Invalid choice. Please enter a number from 1 to 4.")

if __name__ == '__main__':
    main()  # entry point: run the CLI
