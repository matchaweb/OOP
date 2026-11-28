from statease import Dataset, Summary


data = Dataset([10, 20, 20, 30, 40, 50], "Grades")

summary = Summary(data)

print("Dataset:", data.values())
print("Summary:")

for name, result in summary.run().items():
    print(name, ":", result)