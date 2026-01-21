from pathlib import Path
from rich.console import Console

from incidentpulse.ingest import ingest_logs

console = Console()


def main() -> None:
    logs_path = Path("sample_logs")
    events = ingest_logs(logs_path)

    console.print(f"[bold green]Ingested {len(events)} log events[/bold green]")
