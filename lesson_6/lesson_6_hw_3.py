class ResultList(list):
    def success_count(self):
        counter = 0
        for x in self:
            if x["status"] == "passed":
                counter += 1
        return counter

results = ResultList([
    {"status": "passed"},
    {"status": "failed"},
    {"status": "passed"},
])

print(results.success_count())