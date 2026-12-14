class student:
    def __init__(self, name="олег"):
        self.name = name


class group:
    def __init__(self, title):
        self.title = title
        self.students = []

    def add_students(self, *args):
        for person in args:
            self.students.append(person)

    def print_students(self):
        if self.students != []:
            print(f"ученики в группе {self.title}:")
            for person in self.students:
                print(person.name)
        else:
            print(f"в группе {self.title} пока нет учеников.")


s1 = student("максим")
s2 = student("арина")
s3 = student("даня")
s4 = student("оля")

my_group = group("python-1")
my_group.add_students(s1, s2, s3, s4)
my_group.print_students()
