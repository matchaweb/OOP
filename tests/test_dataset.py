from statease import Dataset

data = Dataset([10, 20, 30, 40, 50], "Grades")

print(data)
print("Values:", data.values())
print("Name:", data.name())
print("Number of data:", len(data))

data.add(60)
print("After adding:", data.values())