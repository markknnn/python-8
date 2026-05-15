class Report:
    def __init__(self, result):
        self.result = result

    def show(self):
        print("=" * 30)
        print("ANALYSIS REPORT")
        print("=" * 30)

        print("Total students :", self.result["total_students"])
        print("Total countries :", self.result["total_countries"])

        print("=" * 30)