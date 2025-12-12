import ollama
# Pastikan import variabel config disesuaikan jika Anda mengubah config.py
from config import OLLAMA_MODEL 

def generate_recipe_with_ai(dish_name, preferences=None):
    """
    Generate recipe using Ollama
    """
    prompt = f"Create a complete cooking recipe for {dish_name}. Return the response in JSON format containing: title, prep_time, cook_time, ingredients (list), and steps (list of objects with title and instruction)."
    
    try:
        response = ollama.chat(model=OLLAMA_MODEL, messages=[
            {
                'role': 'user',
                'content': prompt,
            },
        ])
        # Di sini Anda perlu parsing string JSON dari response['message']['content']
        # agar sesuai dengan format dictionary yang diharapkan aplikasi.
        return response['message']['content']
    except Exception as e:
        return f"Error connecting to Ollama: {str(e)}"