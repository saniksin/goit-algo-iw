# Завдання 1. Складання розкладу занять за допомогою жадібного алгоритму

class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = set(can_teach_subjects)
        self.assigned_subjects = set()


def create_schedule(subjects, teachers):
    uncovered = set(subjects)
    schedule = []
    used = set()

    # Скидаємо попередні призначення
    for teacher in teachers:
        teacher.assigned_subjects = set()

    while uncovered:
        best_teacher = None
        best_coverage = set()

        for teacher in teachers:
            if teacher in used:
                continue
            coverage = uncovered & teacher.can_teach_subjects
            if not coverage:
                continue
            if (
                best_teacher is None
                or len(coverage) > len(best_coverage)
                or (len(coverage) == len(best_coverage) and teacher.age < best_teacher.age)
            ):
                best_teacher = teacher
                best_coverage = coverage

        if best_teacher is None:
            return None

        best_teacher.assigned_subjects = set(best_coverage)
        schedule.append(best_teacher)
        used.add(best_teacher)
        uncovered -= best_coverage

    return schedule


if __name__ == '__main__':
    subjects = {
        'Математика',
        'Фізика',
        'Хімія',
        'Інформатика',
        'Біологія',
    }

    teachers = [
        Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', {'Математика', 'Фізика'}),
        Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com', {'Хімія'}),
        Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', {'Інформатика', 'Математика'}),
        Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}),
        Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com', {'Фізика', 'Інформатика'}),
        Teacher('Олена', 'Гриценко', 42, 'o.grytsenko@example.com', {'Біологія'}),
    ]

    schedule = create_schedule(subjects, teachers)

    if schedule:
        print('Розклад занять:')
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(sorted(teacher.assigned_subjects))}\n")
    else:
        print('Неможливо покрити всі предмети наявними викладачами.')
