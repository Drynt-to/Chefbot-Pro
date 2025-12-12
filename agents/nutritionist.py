# agents/nutritionist.py
import json
from utils.llm_client import query_ollama

class NutritionistAgent:
    def calculate_macros(self, dish_name):
        prompt = f"""
        Perkirakan nutrisi untuk satu porsi '{dish_name}'.
        Output JSON only: {{ "calories": 500, "protein": "20g", "carbs": "50g", "fat": "15g", "health_score": 8.5 }}
        """
        
        response = query_ollama([{'role': 'user', 'content': prompt}], json_mode=True)
        
        if response:
            try:
                return json.loads(response)
            except:
                pass
                
        return {
            "calories": "-", "protein": "-", "carbs": "-", "fat": "-", "health_score": "-"
        }