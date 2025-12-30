import asyncio
import subprocess
from typing import Optional

import typer
from sdbus import sd_bus_open_system

from .modules.power import get_battery_info, monitor_battery

# app = typer.Typer()
app = typer.Typer(help="Synshell-cli: A modular system daemon for Arch Linux.")

__version__ = "0.0.1"


def version_callback(value: bool):
    if value:
        print(f"Synshell-cli Version: {__version__}")
        raise typer.Exit()


@app.callback()
def common(
    version: Optional[bool] = typer.Option(
        None,
        "--version",
        "-v",
        callback=version_callback,
        help="Show the version and exit.",
    ),
):
    """
    Common options for Synshell.
    """
    pass


@app.command()
def start():
    """Start the background daemon."""
    print("Starting Synshell Daemon...")
    # background loop here later


@app.command()
def battery(
    percent_only: bool = typer.Option(
        False, "--percent", "-p", help="Output only the percentage number"
    ),
    status_only: bool = typer.Option(
        False, "--status", "-s", help="Output only the charging status"
    ),
):
    """Fetch battery data with formatting options for scripts."""

    async def run():
        bus = sd_bus_open_system()
        data = await get_battery_info(bus)

        if percent_only:
            typer.echo(data["percentage"])
        elif status_only:
            typer.echo(data["state"])
        else:
            typer.echo(f"Battery: {data['percentage']}%")
            typer.echo(f"Status: {data['state']}")

    asyncio.run(run())


@app.command()
def monitor():
    """Start the background monitor for battery and power events."""

    async def run_daemon():
        bus = sd_bus_open_system()
        typer.echo("Synshell Monitor Active. Listening for system signals...")

        await monitor_battery(bus)

    try:
        asyncio.run(run_daemon())
    except KeyboardInterrupt:
        typer.echo("\nMonitor stopped.")


def main():
    app()


if __name__ == "__main__":
    main()
