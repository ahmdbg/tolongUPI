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


def get_request(username):
    try:
        with open(DB_FILE, "r", encoding="utf-8") as file:
            requests = json.load(file)

    except FileNotFoundError:
        console.print(
            Panel(
                "[yellow]No request database found.[/yellow]",
                border_style="yellow"
            )
        )
        return

    except json.JSONDecodeError:
        console.print(
            Panel(
                "[bold red]requests.json contains invalid JSON.[/bold red]",
                border_style="red"
            )
        )
        return

    available_requests = []

    for request in requests:

        if (
            request["status"] == "open"
            and request["pemberi"] != username
        ):
            available_requests.append(request)

    if not available_requests:
        console.print(
            Panel(
                "[yellow]No requests available.[/yellow]\n\n"
                "There are currently no requests that you can take.",
                border_style="yellow"
            )
        )
        return

    # --------------------------------------------------
    # DISPLAY REQUESTS
    # --------------------------------------------------

    table = Table(
        title="AVAILABLE REQUESTS",
        border_style="cyan",
        show_lines=True
    )

    table.add_column("ID", justify="center", style="bold cyan")
    table.add_column("Provider", style="white")
    table.add_column("Category", style="magenta")
    table.add_column("Detail", style="white")
    table.add_column("Reward", justify="right", style="green")

    for request in available_requests:

        table.add_row(
            str(request["id"]),
            request["pemberi"],
            request["jenis"],
            request["deskripsi"],
            f"Rp{request['imbalan']:,}"
        )

    console.print(table)

    try:
        request_id = int(
            console.input(
                "\n[bold yellow]Enter Request ID to get:[/bold yellow] "
            ).strip()
        )

    except ValueError:
        console.print(
            Panel(
                "[bold red]Invalid ID.[/bold red]",
                border_style="red"
            )
        )
        return

    # FIND REQUEST
    for request in requests:

        if request["id"] == request_id:

            # Request already taken
            if request["status"] != "open":
                console.print(
                    Panel(
                        "[bold yellow]Request is no longer available.[/bold yellow]",
                        border_style="yellow"
                    )
                )
                return

            # User trying to take own request
            if request["pemberi"] == username:
                console.print(
                    Panel(
                        "[bold red]You cannot get your own request.[/bold red]",
                        border_style="red"
                    )
                )
                return

            request["status"] = "taken"
            request["penerima"] = username

            # Save changes
            with open(DB_FILE, "w", encoding="utf-8") as file:
                json.dump(
                    requests,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            console.print(
                Panel(
                    "[bold green]Request successfully taken![/bold green]\n\n"
                    f"[bold]Request ID:[/bold] {request['id']}\n"
                    f"[bold]Category:[/bold] {request['jenis']}\n"
                    f"[bold]Reward:[/bold] Rp{request['imbalan']:,}",
                    border_style="green",
                    title="Success"
                )
            )

            return

    console.print(
        Panel(
            "[bold red]Request ID not found.[/bold red]",
            border_style="red"
        )
    )