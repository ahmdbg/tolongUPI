import json
import os

from rich.console import Console
from rich.panel import Panel
from rich.table import Table


console = Console()

DB_FILE = os.path.join(
    os.path.dirname(__file__),
    "requests.json"
)

CATEGORIES = (
    "Desain",
    "Akademik",
    "Programming",
    "Editing"
)


def post_request(username):
    """Create a request and save it to requests.json."""

    console.print(
        Panel(
            "[bold green]CREATE REQUEST[/bold green]",
            border_style="green"
        )
    )

    # CATEGORY
    table = Table(
        title="Request Categories",
        border_style="cyan"
    )

    table.add_column("No.", justify="center", style="bold cyan")
    table.add_column("Category", style="white")

    for index, category in enumerate(CATEGORIES, start=1):
        table.add_row(str(index), category)

    console.print(table)

    try:
        category_choice = int(
            console.input(
                "\n[bold yellow]Choose category number:[/bold yellow] "
            ).strip()
        )

    except ValueError:
        console.print(
            Panel(
                "[bold red]Invalid category choice.[/bold red]",
                border_style="red"
            )
        )
        return

    if not 1 <= category_choice <= len(CATEGORIES):
        console.print(
            Panel(
                "[bold red]Invalid category choice.[/bold red]",
                border_style="red"
            )
        )
        return

    jenis = CATEGORIES[category_choice - 1]

    # DESCRIPTION
    deskripsi = console.input(
        "\n[bold yellow]Description:[/bold yellow] "
    ).strip()

    if not deskripsi:
        console.print(
            Panel(
                "[bold red]Description cannot be empty.[/bold red]",
                border_style="red"
            )
        )
        return

    # REWARD
    try:
        imbalan = int(
            console.input(
                "[bold yellow]Reward (Rp):[/bold yellow] "
            ).strip()
        )

    except ValueError:
        console.print(
            Panel(
                "[bold red]Reward must be a whole number.[/bold red]",
                border_style="red"
            )
        )
        return

    if imbalan <= 0:
        console.print(
            Panel(
                "[bold red]Reward must be greater than zero.[/bold red]",
                border_style="red"
            )
        )
        return

    try:
        with open(DB_FILE, "r", encoding="utf-8") as file:
            requests = json.load(file)

    except FileNotFoundError:
        requests = []

    except json.JSONDecodeError:
        console.print(
            Panel(
                "[bold red]Could not create request.[/bold red]\n"
                "requests.json contains invalid JSON.",
                border_style="red"
            )
        )
        return

    if not isinstance(requests, list):
        console.print(
            Panel(
                "[bold red]Could not create request.[/bold red]\n"
                "requests.json must contain a JSON list.",
                border_style="red"
            )
        )
        return

    request_id = max(
        (
            request["id"]
            for request in requests
            if isinstance(request, dict)
            and isinstance(request.get("id"), int)
            and not isinstance(request.get("id"), bool)
        ),
        default=0,
    ) + 1

    new_request = {
        "id": request_id,
        "pemberi": username,
        "jenis": jenis,
        "deskripsi": deskripsi,
        "imbalan": imbalan,
        "status": "open",
        "penerima": None,
    }

    requests.append(new_request)

    with open(DB_FILE, "w", encoding="utf-8") as file:
        json.dump(
            requests,
            file,
            indent=4,
            ensure_ascii=False
        )

    console.print(
        Panel(
            f"[bold green]Request successfully created![/bold green]\n\n"
            f"[bold]Request ID:[/bold] {request_id}\n"
            f"[bold]Category:[/bold] {jenis}\n"
            f"[bold]Reward:[/bold] Rp{imbalan:,}",
            border_style="green",
            title="Success"
        )
    )