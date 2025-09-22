from pre_retriever.ollama_client import call_ollama

def improve_query(query: str, patient_summary: dict, model: str = "llama3") -> str:
    """
    Reformule la question pour RAG : concise, directe, intégrant les informations patient.
    Résultat : une seule ligne, prête pour le Retriever.
    """
    user_id = patient_summary.get('user_id','Patient')
    gender = patient_summary.get('gender','non spécifié')
    birth_date = patient_summary.get('birth_date')
    age = 2025 - int(birth_date.split("-")[0]) if birth_date else 'non spécifié'
    condition = patient_summary.get('condition','non spécifiée')
    preferences = ', '.join([k for k,v in patient_summary.get('preferences', {}).items() if v]) or 'aucune'

    # Prompt strict
    prompt = f"""
Tu es un expert en reformulation de questions pour un moteur RAG.
Transforme la question suivante en **une seule question concise, directe, ligne unique**, prête pour le Retriever.
Inclut **seulement les informations suivantes** du patient : nom, âge, genre, condition, préférences.
Ne rajoute aucune phrase explicative ou texte supplémentaire.

Profil patient : {user_id}, {gender}, {age} ans, {condition}, préférences : {preferences}
Question originale : "{query}"

Réponse : seulement la question reformulée, une seule ligne, prête pour RAG.
"""
    return call_ollama(prompt, model=model).strip()
