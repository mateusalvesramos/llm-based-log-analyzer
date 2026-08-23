# llm-based-log-analyzer

Script em Python integrado com a API do Gemini para analisar arquivos de log, extrair erros via regex e enviar como requisição ao Gemini para que ele possa: definir a gravidade do erro e propor soluções.

## Tech Stack

[![My Skills](https://skillicons.dev/icons?i=python)](https://skillicons.dev)

## Prerequisites

- Python 3.10+
- Uma chave de API do [Google AI Studio](https://aistudio.google.com/)

## Getting Started

1. **Clone o repositório**:
   ```bash
   git clone [https://github.com/seu-usuario/log-analyzer.git](https://github.com/seu-usuario/log-analyzer.git)
   cd log-analyzer
   ```
2. **Crie e ative o ambiente virtual**:
    ```
    python3 -m venv venv
    source venv/bin/activate  # No Windows: venv\Scripts\activate
    ```
3. **Instale as dependências**:
    ```
    pip install -r requirements.txt
    ```
4. **Configure a chave de API**:
    Linux:
    ```
    export GEMINI_API_KEY="sua_chave_api_aqui"
    ```
    Windows:
    ```
    $env:GEMINI_API_KEY="sua_chave_api_aqui"
    ```
5. **Execute a análise em um arquivo de log**:
    ```
    python main.py analyze app.log
    ```