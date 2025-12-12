# utils/llm_client.py
import ollama
from config import OLLAMA_MODEL

def query_ollama(messages, json_mode=False):
    """
    Fungsi helper untuk memanggil Ollama.
    json_mode=True akan memaksa output format JSON (fitur baru Ollama/Llama3).
    """
    try:
        response = ollama.chat(
            model=OLLAMA_MODEL,
            messages=messages,
            format='json' if json_mode else '', 
        )
        return response['message']['content']
    except Exception as e:
        print(f"Error calling Ollama: {e}")
        return None