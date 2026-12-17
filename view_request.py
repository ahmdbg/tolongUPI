
import json
import os
from datetime import datetime

from invoice import display_invoice
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Confirm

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


def save_requests(requests):
    """Save updated requests to JSON database."""

    try:
        with open(DB_FILE, "w", encoding="utf-8") as file:
            json.dump(requests, file, indent=4)

        return True

    except OSError as error:
        console.print(
            Panel(
                f"[bold red]Failed to save requests: {error}[/bold red]",
                border_style="red"
            )
        )
        return False


def get_status_text(status):
    """Return colored status text."""

    if status == "open":
        return "[bold green]OPEN[/bold green]"

    elif status == "taken":
        return "[bold yellow]TAKEN[/bold yellow]"

    elif status == "submitted":
        return "[bold cyan]SUBMITTED[/bold cyan]"

    elif status == "completed":
        return "[bold green]COMPLETED[/bold green]"

    else:
        return f"[dim]{status.upper()}[/dim]"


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

        table.add_row(
            str(request.get("id", "-")),
            request.get("jenis", "-"),
            request.get("deskripsi", "-"),
            f"Rp{request.get('imbalan', 0):,}",
            get_status_text(status)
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
    table.add_column("Requester", style="white")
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
            get_status_text(status)
        )

    console.print(table)




def display_provider_invoices(username, requests):
    """Allow service providers to view completed invoices."""

    console.print()

    console.print(
        Panel(
            "[bold green]INVOICE LOOKUP[/bold green]\n"
            "[dim]Enter the Request ID of your completed work.[/dim]",
            border_style="green"
        )
    )

    if not Confirm.ask(
        "\n[bold yellow]Would you like to view an invoice?[/bold yellow]",
        default=False
    ):
        return

    request_id = console.input(
        "\n[bold cyan]Enter Request ID: [/bold cyan]"
    ).strip()

    selected = next(
        (
            request for request in requests
            if str(request.get("id")) == request_id
            and request.get("penerima") == username
        ),
        None
    )

    if selected is None:
        console.print(
            "[bold red]Request not found or does not belong to you.[/bold red]"
        )
        return

    if selected.get("status") != "completed":
        console.print(
            "[bold yellow]This request has not been completed yet.[/bold yellow]"
        )
        return

    display_invoice(selected)



def confirm_submitted_request(username, requests):
    """
    Allow the original requester to review and confirm
    a result submitted by the receiver.
    """

    submitted = [
        request for request in requests
        if request.get("pemberi") == username
        and request.get("status") == "submitted"
    ]

    if not submitted:
        return

    console.print()

    console.print(
        Panel(
            "[bold cyan]RESULT CONFIRMATION[/bold cyan]\n"
            "[dim]Review submitted results and confirm completed requests.[/dim]",
            border_style="cyan"
        )
    )

    table = Table(
        border_style="cyan",
        show_lines=True
    )

    table.add_column("ID", justify="center", style="bold cyan")
    table.add_column("Provider")
    table.add_column("Category", style="magenta")
    table.add_column("Description")

    for request in submitted:
        table.add_row(
            str(request.get("id", "-")),
            request.get("penerima", "-"),
            request.get("jenis", "-"),
            request.get("deskripsi", "-")
        )

    console.print(table)

    if not Confirm.ask(
        "\n[bold yellow]Review a submitted result?[/bold yellow]",
        default=False
    ):
        return

    request_id = console.input(
        "\n[bold cyan]Enter Request ID: [/bold cyan]"
    ).strip()

    selected = next(
        (
            request for request in submitted
            if str(request.get("id")) == request_id
        ),
        None
    )

    if selected is None:
        console.print("[bold red]Invalid Request ID.[/bold red]")
        return

    # Display submitted result
    result = selected.get("hasil") or {}

    console.print(
        Panel(
            f"[bold]Request ID:[/bold] {selected.get('id')}\n"
            f"[bold]Provider:[/bold] {selected.get('penerima', '-')}\n"
            f"[bold]Category:[/bold] {selected.get('jenis', '-')}\n\n"
            f"[bold cyan]SUBMITTED RESULT[/bold cyan]\n"
            f"{result.get('deskripsi', 'No description provided.')}\n\n"
            f"[bold]File Reference:[/bold]\n"
            f"{result.get('file_reference') or 'No file attached.'}\n\n"
            f"[bold]Submission Time:[/bold]\n"
            f"{result.get('waktu_submit', '-')}",
            title="REVIEW SUBMITTED RESULT",
            border_style="cyan"
        )
    )

    if not Confirm.ask(
        "\n[bold yellow]Confirm that this request has been completed?[/bold yellow]",
        default=False
    ):
        console.print(
            "[yellow]Confirmation cancelled. Request remains submitted.[/yellow]"
        )
        return

    # Update request status
    selected["status"] = "completed"
    selected["confirmed_by"] = username

    selected["waktu_konfirmasi"] = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    if save_requests(requests):
        console.print(
            Panel(
                "[bold green]REQUEST COMPLETED![/bold green]\n"
                "[dim]The submitted result has been confirmed successfully.[/dim]",
                border_style="green"
            )
        )

        # Display invoice to the requester
        display_invoice(selected)



def view_request(username):
    """Main function for viewing requests and invoices."""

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

    # Allow requester to confirm submitted results
    confirm_submitted_request(username, requests)

    # Display provider invoice lookup
    display_provider_invoices(username, requests)

    console.input(
        "\n[dim]Press Enter to return to dashboard...[/dim]"
    )
