from pymysql import connect, cursors

def connection(sql: str, params: tuple = ()):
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
    db_connection.commit()
    cursor.close()
    db_connection.close()


def add_student():
    try:
        fullname = input("Enter Full Name: ")
        email = input("Enter Email Address: ")
        while True:
            age = int(input("Enter Age: "))
            if 16 < age <= 100:
                break
            else:
                print("Yosh 16 dan katta bo'lishi kerak")
        sql = """INSERT INTO students(fullname,email,age) VALUES(%s,%s,%s)"""
        params = (fullname, email, age)
        connection(sql, params)
        print("Student added successfully!")
    except:
        pass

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
view_student()