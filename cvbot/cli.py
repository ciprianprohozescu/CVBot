from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console

from cvbot.config import load_settings
from cvbot.pipeline import build_profile_and_docs
from cvbot.render import write_outputs

app = typer.Typer(help="Generate tailored CV and motivation letters from profile + job inputs.")
console = Console()


@app.command()
def build(
    linkedin: Path = typer.Option(..., exists=True, readable=True, help="Path to LinkedIn text/pdf."),
    github_username: str | None = typer.Option(
        None,
        help="GitHub username (optional but recommended).",
    ),
    job: Path | None = typer.Option(None, exists=True, readable=True, help="Path to job posting text file."),
    job_url: str | None = typer.Option(None, help="URL of job posting page."),
    out_dir: Path = typer.Option(Path("outputs"), help="Output folder."),
) -> None:
    """
    Build profile + tailored documents.
    """
    try:
        settings = load_settings()
        profile, _, docs = build_profile_and_docs(
            settings=settings,
            linkedin_path=linkedin,
            github_username=github_username,
            job_path=job,
            job_url=job_url,
        )
        write_outputs(out_dir=out_dir, profile=profile, docs=docs)
    except Exception as exc:
        console.print(f"[red]Error:[/red] {exc}")
        raise typer.Exit(code=1)

    console.print("[green]Done.[/green] Files written:")
    console.print(f"- {out_dir / 'CV.md'}")
    console.print(f"- {out_dir / 'MotivationLetter.md'}")
    console.print(f"- {out_dir / 'profile.json'}")


if __name__ == "__main__":
    app()

