"""CLI script for the three_r_package_demo package."""

import click

from three_r_package_demo.three_r_package_demo import (
    calculate_mean,
    hello_world,
)


@click.command()
@click.option("--message", help="Type a message to say")
@click.option(
    "--input",
    "input_file",
    type=click.Path(exists=True, dir_okay=False),
    help="Path to input CSV file",
)
@click.version_option(package_name="3R-package-demo")
def three_r_package_demo_cli(message, input_file):
    """Example command-line tool."""

    if input_file:
        results = calculate_mean(input_file)

        for device, mean in sorted(results.items()):
            click.echo(f"{device}\t{mean:.2f}")

    elif message is not None:
        click.echo(hello_world(message))

    else:
        message = click.prompt("message")
        click.echo(hello_world(message))
