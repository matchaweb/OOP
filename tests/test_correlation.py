from statease import Dataset, Correlation


hours = Dataset([1, 2, 3, 4, 5], "Study Hours")
scores = Dataset([60, 70, 80, 90, 100], "Scores")

result = Correlation(hours, scores)

print("Study Hours:", hours.values())
print("Scores:", scores.values())
print("Correlation:", result.compute())