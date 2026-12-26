import heapq
import json
from collections import Counter, defaultdict, deque

def unique_students():
    names = ["Ali", "Sara", "ali", "Hina", "SARA", "Ahmed"]
    unique = {name.title() for name in names}  
    print("All entries     :", names)
    print("Unique students :", sorted(unique))
    print("Duplicates found:", len(names) - len(unique))

def student_marks():
    marks = {"Ali": 78, "Sara": 45, "Hina": 91, "Ahmed": 66}
    passed = {name: score for name, score in marks.items() if score >= 50}
    failed = [name for name, score in marks.items() if score < 50]
    average = sum(marks.values()) / len(marks)
    print("All marks :", marks)
    print("Passed    :", passed)
    print("Failed    :", failed)
    print("Average   :", average)
    print("Hina got  :", marks.get("Hina", "Not found"))

def browser_history():
    history = []
    for page in ["google.com", "youtube.com", "github.com", "python.org"]:
        history.append(page)
        print("Opened:", page)
    while len(history) > 1:
        history.pop()
        print("Back to:", history[-1])
def bank_queue():
    queue = deque(["Ali", "Sara", "Hina"])
    queue.append("Ahmed")
    print("Waiting:", list(queue))
    while queue:
        person = queue.popleft()
        print("Serving:", person, "| Left:", len(queue))

def top_scorers():
    scores = [(72, "Ali"), (95, "Sara"), (64, "Ahmed"),
              (88, "Hina"), (91, "Bilal")]
    for position, (score, name) in enumerate(heapq.nlargest(3, scores), 1):
        print(position, name, score)

def city_locations():
    cities = {"Faisalabad": (31.45, 73.13),
              "Lahore": (31.55, 74.34),
              "Multan": (30.16, 71.52)}
    for city, (latitude, longitude) in cities.items():
        print(f"{city:<12} latitude {latitude}, longitude {longitude}")

def department_groups():
    students = [("Ali", "SE"), ("Sara", "CS"), ("Hina", "SE"),
                ("Ahmed", "IT"), ("Bilal", "CS")]
    groups = defaultdict(list)
    for name, department in students:
        groups[department].append(name)
    for department, names in groups.items():
        print(department, ":", names)

def word_count():
    with open("notes.txt", "w") as file:
        file.write("python is easy\n")
        file.write("python is powerful\n")
        file.write("I am learning python\n")

    with open("notes.txt") as file:
        words = [word.lower() for line in file for word in line.split()]

    print("Total words:", len(words))
    for word, count in Counter(words).most_common(3):
        print(word, "=", count)

class Book:
    def __init__(self, title, author, available=True):
        self.title = title
        self.author = author
        self.available = available

class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book):
        self.books[book.title] = book
        print("Added:", book.title)

    def borrow_book(self, title):
        if title not in self.books:
            print("Not found:", title)
        elif not self.books[title].available:
            print("Already borrowed:", title)
        else:
            self.books[title].available = False
            print("Borrowed:", title)

    def return_book(self, title):
        if title in self.books:
            self.books[title].available = True
            print("Returned:", title)

    def save(self):
        data = [vars(book) for book in self.books.values()]
        with open("library.json", "w") as file:
            json.dump(data, file, indent=4)
        print("Saved to library.json")

    def show_saved(self):
        with open("library.json") as file:
            for book in json.load(file):
                status = "Available" if book["available"] else "Borrowed"
                print(f"{book['title']} by {book['author']} - {status}")

def library_system():
    library = Library()
    library.add_book(Book("Clean Code", "Robert Martin"))
    library.add_book(Book("Fluent Python", "Luciano Ramalho"))
    library.borrow_book("Clean Code")
    library.borrow_book("Clean Code")
    library.borrow_book("Java Basics")
    library.return_book("Clean Code")
    library.borrow_book("Fluent Python")
    library.save()
    library.show_saved()

problems = [unique_students, student_marks, browser_history, bank_queue,
            top_scorers, city_locations, department_groups, word_count,
            library_system]

for number, problem in enumerate(problems, 1):
    print(f"--- Problem {number}: {problem.__name__} ---")
    problem()