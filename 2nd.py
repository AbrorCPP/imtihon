from pymysql import connect, cursors

def connection(sql: str, params: tuple = (), fetchall=False, fetchone=False):
    db_connection = connect(
        host='localhost',
        user='root',
        password='12345',
        database='univercity_db',
        port=3306,
        cursorclass=cursors.DictCursor
    )

    cursor = db_connection.cursor()
    cursor.execute(sql, params)

    result = None
    if fetchone:
        result = cursor.fetchone()
    elif fetchall:
        result = cursor.fetchall()

    db_connection.commit()
    cursor.close()
    db_connection.close()

    return result


def add_student():
    try:
        fullname = input("Fullname: ")
        email = input("Email: ")

        while True:
            age = int(input("Age: "))
            if age > 16:
                break
            else:
                print("Yosh 16 dan katta bo‘lishi kerak")

        sql = """INSERT INTO students(fullname,email,age) VALUES(%s,%s,%s)"""
        params = (fullname, email, age)

        connection(sql, params)
        print("Student added successfully!")

    except Exception as e:
        print("Error:", e)


def view_student():
    sql = "SELECT * FROM students"
    students = connection(sql, fetchall=True)

    if not students:
        print("No students found.")
        return

    for s in students:
        print(f"""
ID: {s['id']}
Name: {s['fullname']}
Email: {s['email']}
Age: {s['age']}
-------------------------
""")

def update_email():
    view_student()
    try:
        id = int(input("IDni kiriting: "))
        new_email = input("Yangi email: ")
        sql = "UPDATE students SET email = %s WHERE id = %s"
        params = (new_email, id)
        connection(sql, params)
        print("Yangilandi!")
    except Exception as e:
        print("Xato topildi")

def delete_student():
    view_student()
    try:
        id = int(input("IDni kiriting: "))
        sql = "DELETE FROM students WHERE id = %s"
        params = (id,)
        connection(sql, params)
        print("O'chirildi")
    except Exception as e:
        print("Xato topildi")

while True:
    a = input("1.student qo'shish\n"
              "2.Student ko'rish\n"
              "3.Student emailini yangilash\n"
              "4.Student o'chirish\n"
              "5.Chiqish")
    if a == "1":
        add_student()
    elif a == "2":
        view_student()
    elif a == "3":
        update_email()
    elif a == "4":
        delete_student()
    else:
        break

