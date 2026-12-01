"""CLI script for the three_r_package_demo package. This will be called on the command line"""

import click

from three_r_package_demo.three_r_package_demo import hello_world


@click.command()
@click.option("--message", prompt="message", help="Type a message to say")
@click.version_option()
def three_r_package_demo_cli(message):
    """Example script. This function is referenced in setup.cfg"""
    click.echo(hello_world(message))
