import typer
import asyncio
from sdbus import sd_bus_open_system
from .modules.power import get_battery_info
from typing import Optional

# Create the main Typer app
app = typer.Typer(help="Synshell-cli: A modular system daemon for Arch Linux.")

__version__ = "0.0.1"

def version_callback(value: bool):
    if value:
        print(f"Synshell-cli Version: {__version__}")
        raise typer.Exit()

@app.callback()
def common(
    version: Optional[bool] = typer.Option(
        None, "--version", "-v", callback=version_callback, help="Show the version and exit."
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
    # We will put the background loop here later

@app.command()
def battery():
    """Fetch current battery percentage and charging state."""
    async def run():
        bus = sd_bus_open_system()
        data = await get_battery_info(bus)
        
        # Color formatting with Typer
        color = typer.colors.GREEN if data['percentage'] > 20 else typer.colors.RED
        typer.secho(f"Battery: {data['percentage']}%", fg=color, bold=True)
        typer.echo(f"Status: {data['state']}")

    asyncio.run(run())

def main():
    app()

if __name__ == "__main__":
    main()
