from login import register, login
from get_request import get_request
from post_request import post_request
from view_request import view_request
from submit_result import submit_result

from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.align import Align

console = Console()

def clear_screen():
    """Clear the terminal screen."""
    console.clear()


def pause():
    """Pause until the user presses Enter."""
    console.input(
        "\n[dim]Press Enter to continue...[/dim]"
    )


# MAIN TITLE
def show_title():
    title = Text()
    title.append("T O L O N G", style="bold cyan")
    title.append(" ")
    title.append("U P I", style="bold white")

    subtitle = Text(
        "\nCommunity Request & Assistance System",
        style="dim white"
    )

    content = Text.assemble(title, subtitle)

    console.print(
        Panel(
            Align.center(content),
            border_style="cyan",
            padding=(1, 4)
        )
    )


# MAIN MENU
def show_main_menu():
    clear_screen()
    show_title()

    menu = """
[bold cyan]1.[/bold cyan] Register
[bold cyan]2.[/bold cyan] Login
[bold cyan]3.[/bold cyan] Exit
"""

    console.print(
        Panel(
            menu,
            title="[bold white]Main Menu[/bold white]",
            border_style="blue",
            padding=(1, 3)
        )
    )


# USER DASHBOARD
def dashboard(username):

    while True:
        clear_screen()

        title = Text()
        title.append("T O L O N G", style="bold cyan")
        title.append(" ")
        title.append("U P I", style="bold white")

        console.print(
            Panel(
                Align.center(title),
                subtitle=f"[dim]Logged in as: {username}[/dim]",
                border_style="green"
            )
        )

        menu = """
[bold cyan]1.[/bold cyan] Create Request
[bold cyan]2.[/bold cyan] View Requests
[bold cyan]3.[/bold cyan] Get Request
<<<<<<< HEAD
[bold cyan]4.[/bold cyan] Submit Request
=======
[bold cyan]4.[/bold cyan] Submit Result
>>>>>>> b7ce947f7d881189e60c0e6e34d594b7b8785b8b
[bold red]5.[/bold red] Logout
"""

        console.print(
            Panel(
                menu,
                title="[bold white]Dashboard[/bold white]",
                border_style="cyan",
                padding=(1, 3)
            )
        )

        choice = console.input(
            "[bold yellow]Select an option:[/bold yellow] "
        ).strip()

        # CREATE REQUEST
        if choice == "1":
            clear_screen()

            console.print(
                Panel(
                    "[bold green]Create Request[/bold green]",
                    border_style="green"
                )
            )

            post_request(username)

            pause()

        # VIEW REQUESTS
        elif choice == "2":
            view_request(username)

        # GET REQUEST
        elif choice == "3":
            clear_screen()

            console.print(
                Panel(
                    "[bold cyan]Get Request[/bold cyan]",
                    border_style="cyan"
                )
            )

            get_request(username)

            pause()

        # SUBMIT RESULT
        elif choice == "4":
            clear_screen()

            console.print(
                Panel(

                    "[bold cyan]Submit Request[/bold cyan]",

                    "[bold cyan]Submit Result[/bold cyan]",
            )
            )
            submit_result(username) 

            pause()

        # LOGOUT
        elif choice == "5":
            clear_screen()

            console.print(
                Panel(
                    "[bold green]Successfully logged out.[/bold green]",
                    border_style="green"
                )
            )

            pause()
            break

        else:
            console.print(
                Panel(
                    "[bold red]Invalid option.[/bold red]\n"
                    "Please select 1, 2, 3, 4, or 5.",
                    border_style="red"
                )
            )

            pause()

def main():

    while True:

        show_main_menu()

        choice = console.input(
            "\n[bold yellow]Select an option:[/bold yellow] "
        ).strip()

        # REGISTER
        if choice == "1":
            clear_screen()

            console.print(
                Panel(
                    "[bold green]Create a New Account[/bold green]",
                    border_style="green"
                )
            )

            register()

            pause()

        # LOGIN
        elif choice == "2":
            clear_screen()

            console.print(
                Panel(
                    "[bold cyan]Login[/bold cyan]",
                    border_style="cyan"
                )
            )

            username = login()

            # login should return the username if authentication succeeds.
            if username:
                dashboard(username)

            else:
                console.print(
                    Panel(
                        "[bold red]Login failed.[/bold red]\n"
                        "Incorrect username or password.",
                        border_style="red"
                    )
                )

                pause()

        elif choice == "3":
            clear_screen()

            console.print(
                Panel(
                    "[bold cyan]Thank you for using TOLONG UPI.[/bold cyan]\n\n"
                    "[dim]Goodbye![/dim]",
                    border_style="cyan",
                    padding=(1, 3)
                )
            )

            break
        else:
            console.print(
                Panel(
                    "[bold red]Invalid option.[/bold red]\n"
                    "Please select 1, 2, or 3.",
                    border_style="red"
                )
            )

            pause()

if __name__ == "__main__":
    main()


