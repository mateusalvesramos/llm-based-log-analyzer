import os
from google import genai
from app.parser import extract_errors

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

error_list = extract_errors("app.log")
errors = "".join(error_list)

prompt = f"""
Você é um especialista em SRE e infraestrutura. 
Análise o seguinte trecho de log de erro e responda em formato direto:
1. Causa raiz do problema.
2. Gravidade (Baixa, Média, Alta).
3. Ação recomendada para correção.

Log:
{errors}
"""

response = client.models.generate_content(model="gemini-3.6-flash", contents=prompt,)

print(response.text)