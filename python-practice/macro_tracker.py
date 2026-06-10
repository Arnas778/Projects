def calculate_macros(bodyweight, goal):
    if goal == "cut":
        total_calories = bodyweight * 28
    elif goal == "maintain":
        total_calories = bodyweight * 31
    else:
        total_calories = bodyweight * 33

    protein_grams = bodyweight * 2.35
    fat_grams = bodyweight * 1
    protein_calories = protein_grams * 4
    fat_calories = fat_grams * 9
    carb_grams = (total_calories - (protein_calories + fat_calories)) / 4

    return total_calories, protein_grams, fat_grams, carb_grams

bodyweight = float(input("Enter your bodyweight in kg: "))
goal = input("Goal - cut, maintain, or bulk? ").lower()

calories, protein, fat, carbs = calculate_macros(bodyweight, goal)

print("Calories (kcal):", round(calories, 1))
print("protein (g):", round(protein, 1))
print("fat (g):", round(fat, 1))
print("carbohydrates (g):", round(carbs, 1))
