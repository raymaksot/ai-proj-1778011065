import pytest
import datetime
import sys
from main import main, get_plant_art, PLANT_ART

# Fixture to make datetime.date.today return a fixed date
@pytest.fixture(autouse=True)
def mock_today(monkeypatch):
    monkeypatch.setattr('datetime.date.today', lambda: datetime.date(2023, 1, 1))


def test_no_args(capsys):
    """No arguments: default habit, no answers, simulation ends immediately."""
    monkeypatch.setattr(sys, 'argv', ['prog'])
    main()
    captured = capsys.readouterr().out
    assert "habit" in captured.lower()  # generic naming present
    assert "No answers provided" in captured
    assert "Day 1" in captured


def test_habit_only(capsys, monkeypatch):
    """Only habit given, no answers, simulation ends."""
    monkeypatch.setattr(sys, 'argv', ['prog', 'Exercise'])
    main()
    captured = capsys.readouterr().out
    assert "Exercise" in captured
    assert "No answers provided" in captured
    assert "Day 1" in captured


def test_single_yes(capsys, monkeypatch):
    """One 'y' increases streak to 1 and stage to 1."""
    monkeypatch.setattr(sys, 'argv', ['prog', 'Generic', 'y'])
    main()
    captured = capsys.readouterr().out
    assert "Current streak: 1 day(s)" in captured
    # stage 1 art should appear
    assert get_plant_art(1).strip() in captured.strip()
    assert "End of provided answers" in captured


def test_yes_then_no_resets(capsys, monkeypatch):
    """A 'y' then 'n' resets streak and stage back to 0."""
    monkeypatch.setattr(sys, 'argv', ['prog', 'Generic', 'y', 'n'])
    main()
    captured = capsys.readouterr().out
    # After first day
    assert "Current streak: 1 day(s)" in captured
    # After second day: streak 0, stage 0 art
    assert "Current streak: 0 day(s)" in captured
    assert get_plant_art(0).strip() in captured.strip()
    assert "Day 2" in captured


def test_multiple_yes_caps_stage(capsys, monkeypatch):
    """Five consecutive 'y's give stage 5, sixth keeps stage at 5."""
    monkeypatch.setattr(sys, 'argv', ['prog', 'Generic', 'y', 'y', 'y', 'y', 'y', 'y'])
    main()
    captured = capsys.readouterr().out
    # After fifth day
    assert "Current streak: 5 day(s)" in captured
    # stage 5 art should appear
    assert get_plant_art(5).strip() in captured.strip()
    # After sixth day, streak 6
    assert "Current streak: 6 day(s)" in captured
    # stage still 5 art
    assert get_plant_art(5).strip() in captured.strip()
    # Day 6 is present
    assert "Day 6" in captured


def test_quit_early(capsys, monkeypatch):
    """'q' terminates simulation immediately, no further days processed."""
    monkeypatch.setattr(sys, 'argv', ['prog', 'Generic', 'y', 'q'])
    main()
    captured = capsys.readouterr().out
    assert "Thank you for gardening!" in captured
    # No second day printed after quit
    assert "Day 2" not in captured


def test_invalid_input_skips_day(capsys, monkeypatch):
    """Invalid input is reported but day does not advance."""
    monkeypatch.setattr(sys, 'argv', ['prog', 'Generic', 'x'])
    main()
    captured = capsys.readouterr().out
    assert "Invalid input" in captured
    # No Day 2 header because date didn't advance
    assert "Day 2" not in captured
    # Still ends normally
    assert "End of provided answers" in captured


def test_get_plant_art_caps_negative():
    """get_plant_art returns art for stage 0 when given negative value."""
    art_negative = get_plant_art(-1)
    art_zero = get_plant_art(0)
    assert art_negative == art_zero


def test_get_plant_art_caps_excess():
    """get_plant_art returns art for max stage (5) for any stage >=5."""
    art_six = get_plant_art(6)
    art_five = get_plant_art(5)
    assert art_six == art_five


def test_habit_whitespace_becomes_generic(capsys, monkeypatch):
    """Habit consisting only of spaces becomes 'Generic'."""
    monkeypatch.setattr(sys, 'argv', ['prog', '   ', 'y'])
    main()
    captured = capsys.readouterr().out
    assert "Generic" in captured
    # Should still show "water" vs "tend"? The code:
    # "Each day you {'water' if habit != 'Generic' else 'tend'} your plant..."
    # Since habit becomes "Generic", "tend" is used.
    assert "tend" in captured