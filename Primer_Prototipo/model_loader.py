import json
from pathlib import Path

DEFAULT_JSON='models.json'

def load_models_category(options, json_path=DEFAULT_JSON):
    """
    Load models from JSON according to category numbers.
    
    Args:
        categories: str, comma-separated numbers (e.g., "1,2")
        json_path: path to the JSON file with models
    
    Returns:
        List of selected models
    """
    path=Path(json_path)
    if not path.exists():
        raise FileNotFoundError(f"The file {json_path} doesn't exist")
    with open(path,'r',encoding="UTF-8") as file:
        data=json.load(file)
    
    result_models=[]
    for opt in options.split(","):
        opt=opt.strip()
        if opt == "1":
            result_models.extend(data["LLM"].get("FREE_MODELS", []))
            print(f"Resultados: {result_models}")
        elif opt == "2":
            result_models.extend(data["LLM"].get("PAY_MODELS", []))
        else:
            print('Option not recognized, skipping')

    return result_models
    

## ELIMINAR TRAS COMPROBAR FUNCIONAMIENTO ##

def pruebas():
    modelo_prueba=[{"name": "meta-llama/llama-3.3-70b-instruct:free", "origin": "USA", "size": "70B"}]
    return modelo_prueba