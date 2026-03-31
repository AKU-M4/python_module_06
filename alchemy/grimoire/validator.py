def validate_ingredients(ingredients: str) -> str:
    valid_input = ["fire", "water", "earth", "air"]

    if any(element in ingredients.lower() for element in valid_input):
        return f"{ingredients} VALID"
    else:
        return f"{ingredients} INVALID"
