class Student:

  def __init__(self, name, age, grade):
    self.name = name
    self.age = age
    self.grade = grade

  def show(self):
    print(f"Name: {self.name}\nAge: {self.age}\nGrade: {self.grade}")
    print("=" * 20 + "\n")

  @classmethod
  def from_string(cls, string):
    """Create Student object from hyphen-separated string (name-age-grade)."""
    name, age, grade = string.strip().split('-')
    return cls(name, age, grade)

  @classmethod
  def from_file(cls, string):
    """Create Student object from comma-separated string (name,age,grade)."""
    name, age, grade = string.strip().split(',')
    return cls(name, age, grade)

  @classmethod
  def from_space(cls, string):
    """Create Student object from space-separated string (name age grade)."""
    name, age, grade = string.strip().split(" ")
    return cls(name, age, grade)


def load_students_from_hyphen_file():
  with open("student.txt", "r") as f:
    lines = f.readlines()

  students = [Student.from_string(line) for line in lines]

  for s in students:
    s.show()


def load_students_from_comma_file():
  with open("stu.txt", "r") as f:
    lines = f.readlines()

  students = [Student.from_file(line) for line in lines]
  for s in students:
    s.show()


def load_students_from_space_file():
  with open("child.txt", "r") as f:
    lines = f.readlines()

  students = [Student.from_space(line) for line in lines]
  for s in students:
    s.show()


# Calling the functions
load_students_from_hyphen_file()
load_students_from_comma_file()
load_students_from_space_file()
