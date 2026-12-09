
import main as main_module
import storage
import pytest


@pytest.fixture
def cli_setup(monkeypatch, tmp_path):
    """Prepare temporary storage for CLI tests."""
    test_file = tmp_path / "test_data.json"

    monkeypatch.setattr(storage, "DATA_FILE", test_file)
    monkeypatch.setattr(main_module, "load_data", storage.load_data)
    monkeypatch.setattr(main_module, "save_data", storage.save_data)

    return test_file


@pytest.mark.parametrize(
    "user_inputs, expected_output",
    [
        (
            ["Santhosh", "1", "500", "3", "5"],
            "Deposit successful"
        ),
        (
            ["Santhosh", "2", "100", "5"],
            "Insufficient balance"
        ),
        (
            ["Santhosh", "3", "5"],
            "Current Balance: 0.0"
        ),
        (
            ["Santhosh", "9", "5"],
            "Invalid choice"
        ),
    ],
)
def test_cli_scenarios(cli_setup, monkeypatch, capsys,
                       user_inputs, expected_output):
    """Test different CLI scenarios."""
    inputs = iter(user_inputs)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(inputs))

    main_module.main()

    output = capsys.readouterr().out
    assert expected_output in output


def test_cli_saves_data(cli_setup, monkeypatch):
    """Check whether account data is saved when exiting."""
    inputs = iter(["Santhosh", "1", "500", "5"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(inputs))

    main_module.main()

    saved_data = storage.load_data()
    assert saved_data["Santhosh"] == 500.0
