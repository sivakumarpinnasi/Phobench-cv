"""PhoBench-CV command-line interface."""

from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console

from phobench.backends import StrawberryFieldsBackend
from phobench.core import ConfigurationError, ExperimentConfiguration
from phobench.version import __package_name__, __version__

app = typer.Typer(help="PhoBench-CV: Reproducible CV photonic quantum benchmarking.")
console = Console()


@app.command()
def info() -> None:
    """Display framework version and attribution."""
    console.print(f"[bold]{__package_name__}[/bold] v{__version__}")
    console.print("Developed by Pinnasi Sivakumar | OJANVU Quantum Labs")


@app.command()
def backends() -> None:
    """List available simulation backends and their status."""
    sf_caps = StrawberryFieldsBackend().capabilities()
    console.print(f"- {sf_caps.name} (version: {sf_caps.version})")


@app.command()
def validate(config_path: Path = typer.Argument(..., help="Path to experiment YAML.")) -> None:
    """Validate an experiment YAML configuration."""
    try:
        cfg = ExperimentConfiguration.from_yaml(config_path)
    except ConfigurationError as exc:
        console.print(f"[red]Invalid configuration:[/red] {exc}")
        raise typer.Exit(code=1) from exc
    console.print(f"[green]Valid configuration:[/green] {cfg.experiment.id} ({cfg.experiment.name})")
