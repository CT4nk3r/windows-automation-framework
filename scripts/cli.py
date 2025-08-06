import click
from windows_auto.core import WindowsAutomation

@click.command()
@click.option("--config", default="config.yaml", help="Path to config file")
@click.option("--script", help="Path to Python script to run")
@click.option("--elevated", is_flag=True, help="Run with elevated permissions via PsExec")
def main(config, script, elevated):
    framework = WindowsAutomation(config)
    framework.run_script(script, elevated=elevated)

if __name__ == "__main__":
    main()