import importlib.util
from pathlib import Path

import streamlit as st


st.set_page_config(page_title="Recipe Generator", page_icon="🍲")
st.title("🍲 Recipe Generator")
st.write("Create a recipe from ingredients you have on hand.")


def generate_with_backend(prompt: str):
	backend_path = Path(__file__).with_name("Calling an LLM .py")
	if not backend_path.is_file():
		raise FileNotFoundError(f"Backend not found: {backend_path.name}")

	spec = importlib.util.spec_from_file_location("recipe_llm_backend", backend_path)
	if spec is None or spec.loader is None:
		raise ImportError("Could not load the LLM backend.")
	backend = importlib.util.module_from_spec(spec)
	spec.loader.exec_module(backend)

	function_names = (
    "generate_response",
    "generate_recipe",
    "get_completion",
    "get_response",
    "call_llm",
    "ask_llm",
    "query_llm",
)
	for name in function_names:
		function = getattr(backend, name, None)
		if callable(function):
			return function(prompt)
	raise AttributeError(
		"No supported generation function found in Calling an LLM.py. "
		"Expected one of: " + ", ".join(function_names)
	)


with st.form("recipe_form"):
	ingredients = st.text_area(
		"Ingredients", placeholder="e.g. tomatoes, chickpeas, spinach"
	)
	col1, col2 = st.columns(2)
	with col1:
		cuisine = st.text_input("Cuisine", placeholder="Any")
		dietary = st.text_input("Dietary needs", placeholder="e.g. vegetarian")
	with col2:
		servings = st.number_input("Servings", min_value=1, max_value=20, value=2)
		time_limit = st.number_input("Maximum cooking time (minutes)", min_value=5, value=30)
	submitted = st.form_submit_button("Generate recipe", type="primary")

if submitted:
	if not ingredients.strip():
		st.warning("Enter at least one ingredient.")
	else:
		prompt = (
			"Create a practical recipe using these ingredients: "
			f"{ingredients.strip()}. Cuisine: {cuisine.strip() or 'any'}. "
			f"Dietary needs: {dietary.strip() or 'none'}. Servings: {servings}. "
			f"Maximum cooking time: {time_limit} minutes. Include a title, "
			"ingredient quantities, numbered instructions, and an estimated "
			"total time. Mention any ingredient substitutions if useful."
		)
		try:
			with st.spinner("Generating your recipe..."):
				result = generate_with_backend(prompt)
			if isinstance(result, dict):
				result = result.get("content") or result.get("text") or str(result)
			st.subheader("Your recipe")
			st.markdown(str(result))
		except Exception as error:
			st.error(f"Recipe generation failed: {error}")
