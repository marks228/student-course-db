import sqlite3


class StudentDB:
    def __init__(self):
        self.conn = sqlite3.connect('students.db')
        self.cursor = self.conn.cursor()

    def setup(self):
        # Создаем таблицы
        self.cursor.execute(
            'CREATE TABLE IF NOT EXISTS Students (id INTEGER, name TEXT, surname TEXT, age INTEGER, city TEXT)')
        self.cursor.execute(
            'CREATE TABLE IF NOT EXISTS Courses (id INTEGER, name TEXT, time_start TEXT, time_end TEXT)')
        self.cursor.execute('CREATE TABLE IF NOT EXISTS Student_courses (student_id INTEGER, course_id INTEGER)')

        # Проверяем и добавляем данные
        self.cursor.execute("SELECT COUNT(*) FROM Students")
        if self.cursor.fetchone()[0] == 0:
            self.add_data()

    def add_data(self):
        # Курсы
        self.cursor.execute("INSERT INTO Courses VALUES (1, 'python', '21.07.21', '21.08.21')")
        self.cursor.execute("INSERT INTO Courses VALUES (2, 'java', '13.07.21', '16.08.21')")

        # Студенты
        students = [
            (1, 'Max', 'Brooks', 24, 'Spb'),
            (2, 'John', 'Stones', 15, 'Spb'),
            (3, 'Andy', 'Wings', 45, 'Manhester'),
            (4, 'Kate', 'Brooks', 34, 'Spb')
        ]
        self.cursor.executemany("INSERT INTO Students VALUES (?, ?, ?, ?, ?)", students)

        # Связи
        links = [(1, 1), (2, 1), (3, 1), (4, 2)]
        self.cursor.executemany("INSERT INTO Student_courses VALUES (?, ?)", links)

        self.conn.commit()

    def run_query(self, sql):
        self.cursor.execute(sql)
        return self.cursor.fetchall()

    def test(self):
        print("1. Студенты старше 30 лет:")
        result = self.run_query("SELECT * FROM Students WHERE age > 30")
        print(result)

        print("\n2. Студенты на курсе python:")
        sql = '''
        SELECT Students.* FROM Students
        JOIN Student_courses ON Students.id = Student_courses.student_id
        JOIN Courses ON Student_courses.course_id = Courses.id
        WHERE Courses.name = 'python'
        '''
        result = self.run_query(sql)
        print(result)

        print("\n3. Студенты на python из Spb:")
        sql = '''
        SELECT Students.* FROM Students
        JOIN Student_courses ON Students.id = Student_courses.student_id
        JOIN Courses ON Student_courses.course_id = Courses.id
        WHERE Courses.name = 'python' AND Students.city = 'Spb'
        '''
        result = self.run_query(sql)
        print(result)

    def close(self):
        self.conn.close()


# Использование
db = StudentDB()
db.setup()
db.test()
db.close()