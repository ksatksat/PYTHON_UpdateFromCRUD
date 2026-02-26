import sqlite3
DB_PATH = 'example.db'
# COMMENTS: JKFSNSDFGJSBDKFBDJSBF
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL
        );
    ''')
    conn.commit()
    conn.close()

def create_user(name: str, email: str) -> int:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO users (name, email) VALUES (?, ?);',
        (name, email)
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id

def update_user(user_id: int, new_name: str, new_email: str) -> bool:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    # error was here === 'UPDATE users SET name = ?, email = ? WHERE id = ?;'
    # it was a little extra coma here (it is an error)
    # 'UPDATE users SET name = ?, email = ?, WHERE id = ?;',
    cursor.execute(
        'UPDATE users SET name = ?, email = ? WHERE id = ?;',
        (new_name, new_email, user_id)
    )
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()
    return rows_affected > 0

def get_all_users() -> list:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT id, name, email FROM users;')
    users = cursor.fetchall()
    conn.close()
    return users

def main():
    init_db()
    while True:
        # menu of this app
        print("\nWhat would you like to do?")
        print("1. Create a new user")
        print("2. Update an existing user")
        print("3. View all users")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == '1':
            name = input("Enter name: ").strip()
            email = input("Enter email: ").strip()
            user_id = create_user(name, email)
            print(f'✅ Created user with ID {user_id}')
        elif choice == '2':
            raw_id = input("Enter the ID of the user to update: ").strip()
            if not raw_id.isdigit():
                print("❌ Invalid ID. Please enter a number.")
                continue
            user_id = int(raw_id)
            new_name = input("Enter new name: ").strip()
            new_email = input("Enter new email: ").strip()
            success = update_user(user_id, new_name, new_email)
            if success:
                print(f'✅ Updated user with ID {user_id}')
            else:
                print(f'❌ User with ID {user_id} not found.')
        elif choice == '3':
            users = get_all_users()
            if users:
                print("\nCurrent users: ")
                for uid, uname, uemail in users:
                    print(f" - ID {uid} : {uname} <{uemail}>")
            else:
                print("❌ No users in database yet.")
        elif choice == '4':
            print("💤 Exitinf from the program.")
            break
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()