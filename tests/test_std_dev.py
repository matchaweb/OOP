from statease import Dataset, StdDev


data = Dataset([10, 20, 30, 40, 50], "Grades")

result = StdDev(data)

print("Dataset:", data.values())
print("Standard Deviation:", result.compute())