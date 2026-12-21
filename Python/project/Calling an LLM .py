import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Create Gemini client
client = genai.Client(api_key=api_key)

def generate_recipe(ingredients, cuisine, diet):

    prompt = f"""
    Generate a recipe using these ingredients:

    Ingredients: {", ".join(ingredients)}

    Cuisine: {cuisine}

    Diet: {diet}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text

print("Welcome to the Recipe Generator!")
ingredients = input("Enter ingredients (comma-separated): ").split(",")
cuisine = input("Enter cuisine: ")
diet = input("Enter diet: ")

recipe = generate_recipe(ingredients, cuisine, diet)
print(recipe)