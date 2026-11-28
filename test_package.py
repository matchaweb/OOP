from statease import Dataset, Mean, Median, Mode, Summary

data = Dataset([10, 20, 20, 30, 40, 50], "Grades")

print("Dataset:", data.values())
print("Mean:", Mean(data).compute())
print("Median:", Median(data).compute())
print("Mode:", Mode(data).compute())

print("\nFull Summary:")
print(Summary(data).run())