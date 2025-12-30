import typer
from typing import Optional

# Create the main Typer app
# The 'help' string here appears when you run --help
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
    """Check battery status."""
    print("Battery: 95% (Placeholder)")

def main():
    app()

if __name__ == "__main__":
    main()
