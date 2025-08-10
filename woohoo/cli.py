import os, sys, time, asyncio
from typing import List
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn, TimeElapsedColumn
from rich.text import Text
from .core import run_checks_stream
from .providers.gravatar import Gravatar
from .providers.example_site import ExampleSite

console = Console()

PROVIDERS = [Gravatar, ExampleSite]  # Ajoutez vos providers ici

def status_color(hit) -> str:
    evid = (hit.evidence or "").lower()
    if "ambiguous" in evid or "maybe" in evid:
        return "yellow"
    return "green" if hit.exists else "red"

def format_line(hit) -> Text:
    color = status_color(hit)
    label = "YES" if hit.exists else ("MAYBE" if color == "yellow" else "NO")
    t = Text()
    t.append(f"{hit.service:<18} ", style="bold")
    t.append(label, style=f"bold {color}")
    t.append("  — ")
    t.append(hit.evidence or "", style="dim")
    return t

def donation_footer() -> Text:
    btc = os.getenv("WOOHOO_BTC_ADDRESS", "VOTRE_ADRESSE_BITCOIN_ICI")
    footer = Text()
    footer.append("\n")
    footer.append("BTC Donations : ", style="dim")
    footer.append(btc, style="bold")
    return footer

def main():
    if len(sys.argv) != 2 or "@" not in sys.argv[1]:
        console.print("Usage: [bold]woohoo[/bold] email@example.com")
        sys.exit(1)

    email = sys.argv[1]
    total = len(PROVIDERS)

    start = time.perf_counter()

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        TimeElapsedColumn(),
        transient=True,
        console=console,
    ) as progress:
        task = progress.add_task(f"[bold]Scanning[/bold] {email} — {total} sites", total=total)
        results: List = []

        async def runner():
            async for hit in run_checks_stream(email, PROVIDERS, concurrency=5):
                results.append(hit)
                progress.advance(task)

        asyncio.run(runner())

    for hit in sorted(results, key=lambda h: h.service):
        console.print(format_line(hit))

    elapsed = time.perf_counter() - start
    console.print()
    console.print(f"{total} websites checked in {elapsed:.1f}s.", style="dim")
    console.print(donation_footer())

if __name__ == "__main__":
    main()