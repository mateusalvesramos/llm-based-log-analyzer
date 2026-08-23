import os
from google import genai

def analyze_errors(error_text):

    if not error_text.strip():
        return "Nenhum erro encontrado para analisar."

    client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

    prompt = f"""
    Você é um especialista em SRE e infraestrutura. 
    Análise o seguinte trecho de log de erro e responda em formato direto:
    1. Causa raiz do problema.
    2. Gravidade (Baixa, Média, Alta).
    3. Ação recomendada para correção.

    Log:
    {error_text}
    """

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.text
