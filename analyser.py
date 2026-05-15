class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        country_counts = {}

        for s in self.students:
            country = s["country"]

            if country in country_counts:
                country_counts[country] += 1
            else:
                country_counts[country] = 1

        top_3 = sorted(
            country_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )[:3]

        self.result = {
            "total_students": len(self.students),
            "total_countries": len(country_counts),
            "top_3": top_3,
            "all_countries": country_counts
        }

        return self.result

    def print_results(self):
        print("-" * 30)
        print("Country Analysis")
        print("-" * 30)

        print("Total countries :", self.result["total_countries"])

        print("Top 3 Countries:")

        for i in range(len(self.result["top_3"])):
            country, count = self.result["top_3"][i]
            print(str(i + 1) + ".", country, ":", count)

        print("-" * 30)