import csv

# Load the Titanic passengers dataset
with open("titanic.csv", newline="", encoding="utf-8") as f:
    passengers = list(csv.DictReader(f))

total = len(passengers)
survived = sum(int(p["Survived"]) for p in passengers)

print("Total passengers:", total)
print("Survived:", survived)
print("Survival rate:", round(survived / total * 100, 1), "%")


def survival_rate(column, value):
    group = [p for p in passengers if p[column] == value]
    alive = sum(int(p["Survived"]) for p in group)
    return len(group), round(alive / len(group) * 100, 1)


print("\nSurvival rate by sex:")
for sex in ["female", "male"]:
    count, rate = survival_rate("Sex", sex)
    print(f"  {sex}: {rate} % of {count} passengers")

print("\nSurvival rate by class:")
for pclass in ["1", "2", "3"]:
    count, rate = survival_rate("Pclass", pclass)
    print(f"  Class {pclass}: {rate} % of {count} passengers")
