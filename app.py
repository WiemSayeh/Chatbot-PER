import os
import json
from query_improver import improve_query

INFOS_DIR = "infospersonnalisees"
os.makedirs(INFOS_DIR, exist_ok=True)

def load_patient_profile(user_id):
    file_path = os.path.join(INFOS_DIR, f"{user_id}.json")
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            profile = json.load(f)
        print(f"Profil trouvé pour {user_id}.")
    else:
        profile = {
            "user_id": user_id,
            "gender": "",
            "birth_date": "",
            "condition": "",
            "preferences": {},
            "history": []
        }
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(profile, f, indent=4)
        print(f"Nouveau profil créé pour {user_id}.")
    return profile

def save_patient_profile(user_id, profile):
    file_path = os.path.join(INFOS_DIR, f"{user_id}.json")
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(profile, f, indent=4)

def main():
    print("=== Chatbot Psychiatre Terminal ===")
    user_name = input("Nom de l'utilisateur : ").strip()
    profile = load_patient_profile(user_name)

    # Mettre à jour les infos à chaque session
    gender = input(f"Genre (femme/homme/autre) [{profile.get('gender','')}]: ").strip()
    if gender: profile['gender'] = gender

    birth_date = input(f"Date de naissance (YYYY-MM-DD) [{profile.get('birth_date','')}]: ").strip()
    if birth_date: profile['birth_date'] = birth_date

    condition = input(f"Condition (ex: anxiété, stress) [{profile.get('condition','')}]: ").strip()
    if condition: profile['condition'] = condition

    prefs_input = input(f"Préférences (séparées par des virgules) [{', '.join(profile.get('preferences', {}).keys())}]: ").strip()
    if prefs_input:
        profile['preferences'] = {p.strip(): True for p in prefs_input.split(",") if p.strip()}

    save_patient_profile(user_name, profile)

    while True:
        question = input("\nVotre question (ou tapez 'quit' pour sortir) : ").strip()
        if question.lower() == "quit":
            break

        # Ajouter l'historique
        profile["history"].append(question)
        save_patient_profile(user_name, profile)

        # Reformulation enrichie pour RAG
        reformulated_question = improve_query(question, profile)

        print("\n--- Résultat ---")
        print("Question originale:", question)
        print("Question reformulée pour RAG:", reformulated_question)

if __name__ == "__main__":
    main()
