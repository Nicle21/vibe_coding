def add_recipe(recipes, recipe):
    recipes.append(recipe)

def get_recipes(recipes):
    return recipes

def update_recipe(recipes, index, updated_recipe):
    if 0 <= index < len(recipes):
        recipes[index] = updated_recipe

def delete_recipe(recipes, index):
    if 0 <= index < len(recipes):
        recipes.pop(index)