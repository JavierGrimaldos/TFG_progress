import aiohttp #Sirve para peticiones HTTP asíncronas
import asyncio #Sirve para concurrencia asíncrona
import json
from datetime import datetime
from pathlib import Path

API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = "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"

class Ensemble:
    """
    Asynchronous orchestator for querying multiples LLMs in parallel, in yhis case, using Openrouter.

    This class sends a user prompt to several selected AI models, collects their responses, and saves the results to a JSON.
    """
    def __init__(self, models=None):
        """
        Initialize the ensemble with a list of models.

        Args:
            models (list[dict], optional): A list of model dictionaries with at least a "name" correspondigng to the model identifier.
        """
        self.models = models or []

    async def query_model(self, session, model, prompt: str)-> dict:
        """
        Send a prompt to a single model and return its response.

        Args:
            session (ClientSession): Shared HTTP session for making requests.
            model (dict): Dictionary with model info, containing a "name" key.
            prompt (str): The user's prompt to send to the model.

        Returns:
            dict: Contains model name, response text, and timestamp.
        """
        #model_id = model["name"] if isinstance(model, dict) else model
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        }
        payload={
            "model": model["name"],
            "messages": [{"role":"user","content":prompt}],
            "temperature":0.4 #PONEMOS UNA TEMPERTURA BAJA PARA MAYOR FACILIDAD DE COMPARACIÓN ENTRE IAS
        }
        try:
            async with session.post(API_URL, headers=headers, json=payload) as rep:
                data = await rep.json()
                if "choices" in data:
                    response_text = data ["choices"][0]["message"]["content"]
                else:
                    response_text=f"Error {data}"
        except Exception as e:
            response_text=f"Reuest failed: {e}"

        return {
            "model_name":model["name"],
            "response":response_text,
            "timestamp":datetime.now().isoformat()
        }
    
    async def run (self, prompt:str):
        """
        Execute all model queries concurrently.

        Args:
            prompt (str): The user's input prompt.

        Returns:
            list[dict]: A list of respnoses from all models.
        """
        async with aiohttp.ClientSession() as session:
            tasks=[self.query_model(session, model, prompt) for model in self.models]
            responses = await asyncio.gather(*tasks)
        return responses
    
    def save_results(self, responses, output_dir="C:/Users/javie/Desktop/Universidad/Carrera/TFG/Primer_Prototipo/results"):
        """
        Save model responses to a tiemstamped JSON file.

        Args: 
            responses (list[dict]): Model responses from 'run()'.
            output_dir (str): Directory to store results (default:"results").
        """
        Path(output_dir).mkdir(exist_ok=True, parents=True)
        filename = f"ensemble_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        filepath = Path(output_dir)/filename
        with open(filepath,'w',encoding='UTF-8') as file:
            json.dump(responses, file, indent=2, ensure_ascii=False)
        print(f"Resultados guardados aquí {filepath}") #Borrar linea para proyecto final