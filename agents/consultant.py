# agents/consultant.py
from utils.llm_client import query_ollama

class ConsultantAgent:
    def answer(self, question, current_step_data):
        context = f"""
        User sedang memasak. Saat ini ada di langkah: "{current_step_data['title']}".
        Instruksi langkah ini: "{current_step_data['instruction']}".
        
        User bertanya: "{question}"
        
        Jawablah dengan singkat, ramah, dan membantu sebagai asisten chef.
        """
        
        response = query_ollama([{'role': 'user', 'content': context}])
        return response if response else "Maaf, saya sedang kesulitan berpikir. Coba tanya lagi ya!"