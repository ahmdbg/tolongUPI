import json
import os

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.columns import Columns
from rich.text import Text

console = Console()

DB_FILE = os.path.join(
    os.path.dirname(__file__),
    "requests.json"
)


def load_requests():
    """Load requests from JSON database."""

    try:
        with open(DB_FILE, "r", encoding="utf-8") as file:
            requests = json.load(file)

        if not isinstance(requests, list):
            return []

        return requests

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        console.print(
            Panel(
                "[bold red]Invalid requests.json database.[/bold red]",
                border_style="red"
            )
        )
        return []


def display_created_requests(username, requests):
    """Display requests created by the current user."""

    table = Table(
        title="REQUESTS CREATED BY YOU",
        border_style="cyan",
        show_lines=True
    )

    table.add_column("ID", justify="center", style="bold cyan")
    table.add_column("Category", style="magenta")
    table.add_column("Description")
    table.add_column("Reward", justify="right", style="green")
    table.add_column("Status", justify="center")

    created = [
        request for request in requests
        if request.get("pemberi") == username
    ]

    if not created:
        console.print(
            Panel(
                "[dim]You haven't created any requests yet.[/dim]",
                border_style="dim"
            )
        )
        return

    for request in created:

        status = request.get("status", "unknown")

        if status == "open":
            status_text = "[bold green]OPEN[/bold green]"
        elif status == "taken":
            status_text = "[bold yellow]TAKEN[/bold yellow]"
        elif status == "submitted":
            status_text = "[bold cyan]SUBMITTED[/bold cyan]"
        else:
            status_text = f"[dim]{status.upper()}[/dim]"

        table.add_row(
            str(request.get("id", "-")),
            request.get("jenis", "-"),
            request.get("deskripsi", "-"),
            f"Rp{request.get('imbalan', 0):,}",
            status_text
        )

    console.print(table)


def display_accepted_requests(username, requests):
    """Display requests accepted by the current user."""

    table = Table(
        title="REQUESTS YOU HAVE ACCEPTED",
        border_style="green",
        show_lines=True
    )

    table.add_column("ID", justify="center", style="bold cyan")
    table.add_column("Provider", style="white")
    table.add_column("Category", style="magenta")
    table.add_column("Description")
    table.add_column("Reward", justify="right", style="green")
    table.add_column("Status", justify="center")

    accepted = [
        request for request in requests
        if request.get("penerima") == username
    ]

    if not accepted:
        console.print(
            Panel(
                "[dim]You haven't accepted any requests yet.[/dim]",
                border_style="dim"
            )
        )
        return

    for request in accepted:

        status = request.get("status", "unknown")

        table.add_row(
            str(request.get("id", "-")),
            request.get("pemberi", "-"),
            request.get("jenis", "-"),
            request.get("deskripsi", "-"),
            f"Rp{request.get('imbalan', 0):,}",
            status.upper()
        )

    console.print(table)


def view_request(username):

    console.clear()

    console.print(
        Panel(
            "[bold cyan]MY REQUESTS[/bold cyan]\n"
            "[dim]Monitor your created and accepted requests.[/dim]",
            border_style="cyan",
            padding=(1, 3)
        )
    )

    requests = load_requests()

    # Display requests created by the user
    display_created_requests(username, requests)

    console.print()

    # Display requests accepted by the user
    display_accepted_requests(username, requests)

    console.input(
        "\n[dim]Press Enter to return to dashboard...[/dim]"
    )