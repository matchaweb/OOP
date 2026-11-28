from statease import Dataset, Mode


data = Dataset([10, 20, 20, 30, 40, 20], "Grades")

result = Mode(data)

print("Dataset:", data.values())
print("Mode:", result.compute())