from model_loader import load_models_category,pruebas
from Ensemblers.ensemble_LLM import Ensemble
import asyncio

def main_menu():
    """
    Display the main program menu and handle user selecction.

    Returns:
        int: The chosen option
    """
    print("Welcome to the AI Ensemble Evaluator!")
    print("Select an option:")
    print("1. Choose specific models (In development)")
    print("2. Choose model category")
    
    while True:
        choice = input("Enter 1 or 2: ").strip()
        if choice in ["1", "2", "123456"]: #Recordar borrar la opción de test
            return int(choice)
        print("Invalid input. Please enter 1 or 2.")

async def run_ensemble(models):
    ensemble = Ensemble(models=models)
    prompt=input('\n Enter the prompt to evaluate:') #Ha futuro este paso será automático con la BBDD
    print("\nRunning...")
    results= await ensemble.run(prompt)
    ensemble.save_results(results)
    print('\nDone.')

if __name__ == "__main__":
    option = main_menu()

    if option == 1:
        print("Specific model selection not implemented yet. Placeholder.")
        ##Realizar def en model_loader
    if option == 2:
        print("\nChoose a model category, you can select multiple items separated by commas: ")
        options= input("1.LLM free models. \t2.LLM paying models (Not avalible yet).\n")
        models = load_models_category(options)
        print(f"\nSelected categories: {options} -> Loading {len(models)} models...\n")
    if option == 123456:
        models=pruebas()
        print(f"Modelo:{models}\n Vas bien Javier")

    asyncio.run(run_ensemble(models))

    #prompt = input("Enter the prompt to evaluate: ")

    # orchestrator = AsyncEnsembleOrchestrator(models=models, api_key=api_key)
    # results = asyncio.run(orchestrator.run(prompt))
    # orchestrator.save_results(results)

    # for r in results:
    #     print(f"\n🤖 {r['model_name']} -> {r['response']}")
