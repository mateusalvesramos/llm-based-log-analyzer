import typer
from app.analyzer import analyze_errors
from app.parser import extract_errors

app = typer.Typer(help="Log Analyzer CLI - Diagnóstico de incidentes com IA")

@app.command()
def analyze(log_file: str=typer.Argument(..., help="Caminho do arquivo de log a ser analisado")):
    typer.echo(f"Lendo o arquivo de log: {log_file}...")

    try:

        error_list = extract_errors(log_file)
        errors = "".join(error_list)

        if not errors.strip():
            typer.echo("Nenhum erro encontrado no log.")
            return

        typer.echo("Enviado trechos de erro para a LLM...")
        report = analyze_errors(errors)

        print("=-" * 20)
        print("RELATÓRIO DE INCIDENTE")
        print("=-" * 20)
        print(report)

    except Exception as e:
        typer.echo(f"Erro ao processar: {e}", err=True)

if __name__ == "__main__":
    app()