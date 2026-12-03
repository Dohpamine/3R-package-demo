import pytest

from three_r_package_demo.three_r_package_demo import calculate_mean


def test_calculate_mean(tmp_path):
    """Test mean count for multiple devices."""
    csv_file = tmp_path / "counts.csv"

    csv_file.write_text(
        "device,date,daily_count\n"
        "A,2025-01-01,1\n"
        "A,2025-01-02,2\n"
        "B,2025-01-01,10\n",
        encoding="utf-8",
    )

    result = calculate_mean(csv_file)

    assert result == {
        "A": pytest.approx(1.5),
        "B": pytest.approx(10.0),
    }


def test_same_date(tmp_path):
    """Test multiple records on the same date."""
    csv_file = tmp_path / "counts.csv"

    csv_file.write_text(
        "device,date,daily_count\n"
        "A,2025-01-01,4\n"
        "A,2025-01-01,6\n"
        "A,2025-01-02,10\n",
        encoding="utf-8",
    )

    result = calculate_mean(csv_file)

    assert result["A"] == pytest.approx(10.0)


@pytest.mark.parametrize(
    "content",
    [
        "device,date\nA,2025-01-01\n",
        "device,date,daily_count\nA,2025-01-01,abc\n",
    ],
)
def test_invalid_input(tmp_path, content):
    """Test invalid CSV input."""
    csv_file = tmp_path / "invalid.csv"

    csv_file.write_text(content, encoding="utf-8")

    with pytest.raises(ValueError, match="daily_count"):
        calculate_mean(csv_file)


def test_without_date(tmp_path):
    """Test backward compatibility with CSV without date."""
    csv_file = tmp_path / "counts.csv"

    csv_file.write_text(
        "device,daily_count\n"
        "DEV-A,150\n"
        "DEV-A,198\n"
        "DEV-B,200\n"
        "DEV-B,240\n"
        "DEV-C,250\n"
        "DEV-C,260\n",
        encoding="utf-8",
    )

    assert calculate_mean(csv_file) == {
        "DEV-A": pytest.approx(174.0),
        "DEV-B": pytest.approx(220.0),
        "DEV-C": pytest.approx(255.0),
    }
