from click.testing import CliRunner

from three_r_package_demo.scripts.three_r_package_demo_script import (
    three_r_package_demo_cli,
)


def test_cli_input(tmp_path):
    """Test CSV analysis through the CLI."""
    csv_file = tmp_path / "counts.csv"

    csv_file.write_text(
        "device,date,daily_count\n"
        "A,2025-01-01,4\n"
        "A,2025-01-01,6\n"
        "A,2025-01-02,10\n"
        "B,2025-01-01,20\n",
        encoding="utf-8",
    )

    runner = CliRunner()

    result = runner.invoke(
        three_r_package_demo_cli,
        ["--input", str(csv_file)],
    )

    assert result.exit_code == 0
    assert "A\t10.00" in result.output
    assert "B\t20.00" in result.output


def test_cli_version():
    """Test CLI version output."""
    runner = CliRunner()

    result = runner.invoke(
        three_r_package_demo_cli,
        ["--version"],
    )

    assert result.exit_code == 0
    assert "0.1.0" in result.output
