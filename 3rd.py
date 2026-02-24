from pymysql import connect, cursors

def connection(sql: str, params: tuple = (), fetchall=False, fetchone=False):
    db_connection = connect(
        host='localhost',
        user='root',
        password='12345',
        database='cource_system',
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
    fullname = input("Enter Full Name: ")
    phone = input("Enter Phone Number: ")
    age = int(input("Enter Age: "))
    sql = "INSERT INTO students(fullname, phone, age) VALUES(%s, %s, %s)"
    params = (fullname, phone, age)
    connection(sql, params)
    print("Student added successfully")

def add_cource():
    c_name = input("Enter cource Name: ")
    max_students = int(input("Enter max students: "))
    price = int(input("Enter price: "))
    sql = "INSERT INTO cources(c_name, max_students,price) VALUES(%s, %s,%s)"
    params = (c_name, max_students, price)
    connection(sql, params)
    print("Cource added successfully")

def view_all_students():
    sql = "SELECT * FROM students"
    students = connection(sql,fetchall=True)
    for student in students:
        print(student['id'],student['fullname'], student['phone'], student['age'])

def view_cources():
    sql = "SELECT * FROM cources ORDER BY id DESC"
    cources = connection(sql,fetchall=True)
    for cource in cources:
        print(cource['id'], cource['c_name'], cource['max_students'], cource['price'])

# add_student()
# add_cource()

# view_all_students()
# view_cources()

def apply_student_to_cource():
    print("Students")
    view_all_students()
    print("Cources")
    view_cources()
    sql = "Insert into enrollments(student_id,cource_id) values(%s, %s)"
    params = (input("Enter student ID: "), input("Enter cource ID: "))
    connection(sql,params)
    print("Student added to cource successfully")

def show_students_on_course():
    view_cources()
    id = int(input("Enter course ID: "))

    sql = """
    SELECT s.id, s.fullname, s.phone, s.age
    FROM students s
    INNER JOIN enrollments e ON s.id = e.student_id
    WHERE e.cource_id = %s
    """

    students = connection(sql, (id,), fetchall=True)
    if students:
        for student in students:
            print(student['id'], student['fullname'], student['phone'], student['age'])

def show_cources_on_student():
    view_all_students()
    id = int(input("Enter student ID: "))
    sql = """
       SELECT c.id, c.c_name, c.max_students, c.price
       FROM cources c
       INNER JOIN enrollments e ON c.id = e.cource_id
       WHERE e.student_id = %s
       """
    cources = connection(sql, (id,), fetchall=True)
    if cources:
        for cource in cources:
            print(cource['id'], cource['c_name'], cource['max_students'], cource['price'])

def delete_cource():
    view_cources()
    id = int(input("Enter course ID: "))
    sql = """DELETE FROM cources WHERE id = %s"""
    connection(sql, (id,))

while True:
    a = input("""\n1.Student qo‘shish
2.Kurs qo‘shish
3.Studentni kursga yozish
4.Kursdagi studentlarni ko‘rish
5.Studentning kurslarini ko‘rish
6.Kursni o‘chirish
7.Chiqish\n-->
""")
    if a == "1":
        add_student()
    elif a == "2":
        add_cource()
    elif a == "3":
        apply_student_to_cource()
    elif a == "4":
        show_students_on_course()
    elif a == "5":
        show_cources_on_student()
    elif a == "6":
        delete_cource()
    else:
        break
