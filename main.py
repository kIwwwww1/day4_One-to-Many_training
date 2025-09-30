# Задание 🚀

# Смоделируй в SQLAlchemy следующую ситуацию:
# У тебя есть Курс (например, "Python", "SQLAlchemy", "Data Science").
# Поля: id, title, description.
# У курса есть Студенты, которые на него записаны.
# Поля: id, name, email.
# Каждый студент может принадлежать только одному курсу, но у курса может быть много студентов.

# Что нужно сделать:

# Описать две модели (Course и Student) с нужными полями.
# Настроить связь One-to-Many.
# Создать курс и добавить к нему несколько студентов.
# Вывести:
# список студентов конкретного курса,
# название курса, к которому относится студент


from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, Session, relationship

engine = create_engine('postgresql://postgres:12345@localhost:5432/postgres')
Base = declarative_base()

class Student(Base):
    __tablename__ = 'students'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=True)
    course_id = Column(Integer, ForeignKey('courses.id'))

    course = relationship('Course', back_populates='students')



class Course(Base):
    __tablename__ = 'courses'

    id = Column(Integer, primary_key=True)
    title = Column(String, unique=True, nullable=False)
    description = Column(String, nullable=False)

    students = relationship('Student', back_populates='course')

Base.metadata.create_all(engine)


def create_courses():
    with Session(engine) as session:
        course1 = Course(title='Python Basics', description='Изучение синтаксиса, типов данных и базовых конструкций языка Python')
        course2 = Course(title='Databases & SQLAlchemy', description='Основы проектирования баз данных, SQL и работа с ORM SQLAlchemy')
        course3 = Course(title='Data Science with Python', description='Анализ данных, визуализация и машинное обучение с использованием Python')
        courses = [course1, course2, course3]
        session.add_all(courses)
        session.commit()
        print('Курсы добавлены')

def create_students():
    with Session(engine) as session:
        s1 = Student(name='Danil', email='test1@gmail.com', course_id='2')
        s2 = Student(name='Vika', email='test2@gmail.com', course_id='1')
        s3 = Student(name='Katya', email='test3@gmail.com', course_id='3')
        s4 = Student(name='Kirill', email='test4@gmail.com', course_id='3')
        s5 = Student(name='Eva', email='test5@gmail.com', course_id='1')
        s6 = Student(name='Anton', email='test6@gmail.com', course_id='1')
        students = [s1, s2, s3, s4, s5, s6]
        session.add_all(students)
        session.commit()
        print('Студенты добавлены')

def students_course():
    with Session(engine) as session:
        students = session.query(Student).all()
        for student in students:
            print(f'{student.name}  ==  {student.course.title}')
        print(f'Всего студентов: {len(students)}')

def get_student_by_course():
    _course_id = int(input('Введи id курса: '))
    with Session(engine) as session:
        students = session.query(Student).filter(Student.course_id == _course_id).all()
        for student in students:
            print(f'id {student.id} | {student.name}')
        print(f'Всего: {len(students)}')

