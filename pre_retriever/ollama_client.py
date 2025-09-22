from ollama import generate

def call_ollama(prompt: str, model: str = "mistral"):
    """
    Envoie le prompt au modèle Ollama et retourne uniquement le texte généré.
    """
    response = generate(model=model, prompt=prompt)
    if hasattr(response, "response"):
        return response.response.strip().strip('"')
    elif hasattr(response, "generations") and len(response.generations) > 0:
        return response.generations[0].text.strip()
    elif hasattr(response, "content"):
        return response.content.strip()
    else:
        return str(response)
