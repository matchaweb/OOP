from statease import Dataset, Median

data = Dataset([10, 20, 30, 40, 50], "Grades")

middle = Median(data)

print("Dataset:", data.values())
print("Median:", middle.compute())