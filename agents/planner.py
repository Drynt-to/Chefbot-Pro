# agents/planner.py
import json
from utils.llm_client import query_ollama

class PlannerAgent:
    def generate_plan(self, dish_name):
        print(f"Planner Agent sedang membuat resep untuk: {dish_name}...")
        
        prompt = f"""
        Kamu adalah Chef profesional. Buatkan resep lengkap untuk '{dish_name}'.
        PENTING: Keluarkan output HANYA dalam format JSON valid tanpa teks pengantar.
        
        Struktur JSON harus persis seperti ini:
        {{
            "title": "Nama Masakan Keren",
            "prep_time": "XX mins",
            "cook_time": "XX mins",
            "total_steps": 5,
            "ingredients": [
                {{"item": "Bahan 1", "checked": false, "shop": ["Tokopedia"]}},
                {{"item": "Bahan 2", "checked": false, "shop": null}}
            ],
            "steps": [
                {{
                    "step": 1,
                    "title": "Judul Langkah",
                    "instruction": "Instruksi detail...",
                    "image": "https://source.unsplash.com/800x600/?cooking", 
                    "timer": 0
                }}
            ]
        }}
        """
        
        response = query_ollama([{'role': 'user', 'content': prompt}], json_mode=True)
        
        # Fallback jika gagal generate
        if not response:
            return self._get_fallback_recipe(dish_name)

        try:
            return json.loads(response)
        except json.JSONDecodeError:
            return self._get_fallback_recipe(dish_name)

    def _get_fallback_recipe(self, dish_name):
        # ... Masukkan data dummy static Anda yang lama di sini sebagai cadangan ...
        return {
            "title": f"Classic {dish_name} (Offline Mode)",
            "prep_time": "15 mins",
            # ... dst (copy dari kode lama Anda) ...
        }