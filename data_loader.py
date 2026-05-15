import csv

class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")

        try:
            with open(self.filename, encoding="utf-8") as f:
                reader = csv.DictReader(f)

                for row in reader:
                    self.students.append(row)

            print("Data loaded successfully:", len(self.students), "students")

        except FileNotFoundError:
            print("File not found.")

        return self.students

    def preview(self, n=5):
        print("First", n, "rows:")
        print("-" * 30)

        for i in range(n):
            s = self.students[i]

            print(
                s["student_id"], "|",
                s["age"], "|",
                s["gender"], "|",
                s["country"], "|",
                "GPA:", s["GPA"]
            )

        print("-" * 30)