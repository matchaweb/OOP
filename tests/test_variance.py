from statease import Dataset, Variance


data = Dataset([10, 20, 30, 40, 50], "Grades")

result = Variance(data)

print("Dataset:", data.values())
print("Variance:", result.compute())