class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer):
            if course in self.courses_in_progress and course in lecturer.courses_attached:
                if course in lecturer.grades:
                    lecturer.grades[course].append(grade)
                else:
                    lecturer.grades[course] = [grade]
            else:
                return 'Ошибка'
        else:
            return 'Ошибка'

    def _calculate_average_score(self):
        # Расчет средней оценки для конкретного студента
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        if all_grades:
            return round(sum(all_grades) / len(all_grades), 1)
        else:
            return 0

    def __str__(self):
        average_score = self._calculate_average_score()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {average_score}\n"
                f"Курсы в процессе изучения: {', '.join(self.courses_in_progress)}\n"
                f"Завершенные курсы: {', '.join(self.finished_courses)}\n")

    def __gt__(self, other):
        return self._calculate_average_score() > other._calculate_average_score()

    def __lt__(self, other):
        return self._calculate_average_score() < other._calculate_average_score()

    def __eq__(self, other):
        return self._calculate_average_score() == other._calculate_average_score()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}  # Словарь для хранения оценок по курсам

    def _calculate_average_score(self):
        # Расчет средней оценки для лектора
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        if all_grades:
            return round(sum(all_grades) / len(all_grades), 1)
        else:
            return 0

    def __str__(self):
        average_score = self._calculate_average_score()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {average_score}")

    def __gt__(self, other):
        return self._calculate_average_score() > other._calculate_average_score()

    def __lt__(self, other):
        return self._calculate_average_score() < other._calculate_average_score()

    def __eq__(self, other):
        return self._calculate_average_score() == other._calculate_average_score()


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
                return None
            else:
                student.grades[course] = [grade]
                return None
        else:
            return 'Ошибка'

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}")


# Функция для расчёта средней оценки по группе студентов
def group_average_score(students, course):
    all_grades = []
    for student in students:
        if course in student.grades:
            all_grades.extend(student.grades[course])
    if all_grades:
        return round(sum(all_grades) / len(all_grades), 1)
    else:
        return 0

# Функция для расчёта средней оценки по группе лекторов
def group_average_score_lecturers(lecturers, course):
    all_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            all_grades.extend(lecturer.grades[course])
    if all_grades:
        return round(sum(all_grades) / len(all_grades), 1)
    else:
        return 0

best_student = Student('Alice', 'Smith', 'Female')
best_student.courses_in_progress += ['Python']
some_student = Student('Ruoy', 'Eman', 'your_gender')
some_student.courses_in_progress += ['Python', 'Git']
some_student.finished_courses += ['Введение в программирование']
students = [best_student, some_student]

some_reviewer = Reviewer('Some', 'Buddy')
some_reviewer.courses_attached += ['Python']
cool_reviewer = Reviewer('Bob', 'Johnson')
cool_reviewer.courses_attached += ['Git']
reviewers = [cool_reviewer, some_reviewer]

some_reviewer.rate_hw(best_student, 'Python', 10)
some_reviewer.rate_hw(best_student, 'Python', 10)
some_reviewer.rate_hw(best_student, 'Python', 10)

some_reviewer.rate_hw(some_student, 'Python', 10)
some_reviewer.rate_hw(some_student, 'Python', 9)
some_reviewer.rate_hw(some_student, 'Python', 10)

some_lecturer = Lecturer('Sergei', 'Petrov')
some_lecturer.courses_attached += ['Python']
cool_lecturer = Lecturer('Petr', 'Ivanov')
cool_lecturer.courses_attached += ['Git']
lecturers = [cool_lecturer, some_lecturer]

# Студент ставит оценку своему лектору
best_student.rate_lecture(some_lecturer, 'Python', 8)
best_student.rate_lecture(some_lecturer, 'Python', 9)

some_student.rate_lecture(cool_lecturer, 'Git', 8)
some_student.rate_lecture(cool_lecturer, 'Git', 10)

# Задание 1. Проверка
lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor)) # True
print(isinstance(reviewer, Mentor)) # True
print(lecturer.courses_attached)    # []
print(reviewer.courses_attached)    # []
print()

# Задание 2. Проверка
lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print(student.rate_lecture(lecturer, 'Python', 7))  # None
print(student.rate_lecture(lecturer, 'Java', 8))  # Ошибка
print(student.rate_lecture(lecturer, 'С++', 8))  # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка

print(lecturer.grades)  # {'Python': [7]}
print()

# Задание 3. Проверка
print(some_reviewer)
print()
print(some_lecturer)
print()
print(some_student)
print()

print(some_student > best_student)
print(some_student < best_student)
print(some_student == best_student)
print(some_lecturer > cool_lecturer)
print(some_lecturer < cool_lecturer)
print(some_lecturer == cool_lecturer)
print()

# Задание 4. Проверка

print(f'Средняя оценка по всем студентам в группе Python: {group_average_score(students, 'Python')}')
print(f'Средняя оценка по всем лекторам в группе Python: {group_average_score_lecturers(lecturers, 'Python')}')