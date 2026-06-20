import typer
import copier

app = typer.Typer()


project_starter_repo = "https://github.com/jakub-borusewicz/project_starter"

@app.command()
def main():
    copier.run_copy(src_path=project_starter_repo, dst_path=".", unsafe=True)

if __name__ == "__main__":
    app()