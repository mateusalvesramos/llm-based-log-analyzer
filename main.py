import os
from google import genai

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

sample_log = """
2026-08-22 14:32:10.102 ERROR 12345 --- [main] o.s.b.web.embedded.tomcat.TomcatStarter : 
Error starting ApplicationContext. Exception: org.springframework.beans.factory.BeanCreationException: 
Error creating bean with name 'dataSource': Cannot resolve reference to bean 'entityManagerFactory' 
Caused by: java.net.ConnectException: Connection refused (Connection refused)
"""

prompt = f"""
Você é um especialista em SRE e infraestrutura. 
Análise o seguinte trecho de log de erro e responda em formato direto:
1. Causa raiz do problema.
2. Gravidade (Baixa, Média, Alta).
3. Ação recomendada para correção.

Log:
{sample_log}
"""

response = client.models.generate_content(model="gemini-3.6-flash", contents=prompt,)

print(response.text)