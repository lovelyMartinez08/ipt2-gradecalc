# test_grades.py – ACTIVITY 2 STARTER
# Goal: at least 8 tests, use @pytest.mark.parametrize at least once,
#       and reach at least 90% coverage of grades.py.
#
# Run:   python -m pytest -v
#        python -m pytest --cov=grades --cov-report=term-missing
import pytest

from grades import compute_final_grade, remark


# ---------------------------------------------------------------------
# EXAMPLE (keep it – it counts as 1 of your 8 tests)
# Arrange – Act – Assert, like Slide 17.
# ---------------------------------------------------------------------
def test_typical_scores():
    prelim, midterm, finals = 80, 85, 90             # Arrange
    result = compute_final_grade(prelim, midterm, finals)   # Act
    assert result == pytest.approx(85.5)             # Assert: 24 + 25.5 + 36
    # Tip: use pytest.approx() when comparing decimals (floats).


# ---------------------------------------------------------------------
# TODO 1 – NORMAL VALUES
#   Use @pytest.mark.parametrize to check several (prelim, midterm, finals,
#   expected) rows in ONE test function. Work out each expected value by hand.
# ---------------------------------------------------------------------
@pytest.mark.parametrize(
    "prelim, midterm, finals, expected",
    [
        (80, 85, 90, 85.50),
        (70, 75, 80, 75.50),
        (95, 90, 85, 89.50),
    ],
)
def test_normal_scores(prelim, midterm, finals, expected):
    assert compute_final_grade(prelim, midterm, finals) == pytest.approx(expected)


# ---------------------------------------------------------------------
# TODO 2 – ZERO AND 100
#   What is the final grade when every score is 0? When every score is 100?
# ---------------------------------------------------------------------
def test_zero_scores():
    assert compute_final_grade(0, 0, 0) == pytest.approx(0.00)


def test_maximum_scores():
    assert compute_final_grade(100, 100, 100) == pytest.approx(100.00)


# ---------------------------------------------------------------------
# TODO 3 – THE PASSING BOUNDARY (remark)
#   74.99 -> ?    75 -> ?    (and maybe 75.01, 0, 100)
# ---------------------------------------------------------------------
@pytest.mark.parametrize("grade, expected", [
    (74.99, "FAILED"),
    (75, "PASSED"),
    (75.01, "PASSED"),
    (0, "FAILED"),
    (100, "PASSED"),
])
def test_passing_boundary(grade, expected):
    assert remark(grade) == expected

# ---------------------------------------------------------------------
# TODO 4 – INVALID SCORES
#   Scores below 0 or above 100 must raise ValueError.
#   Check each position (prelim, midterm, finals), e.g. -1 and 101.
#       with pytest.raises(ValueError):
#           compute_final_grade(...)
# ---------------------------------------------------------------------
@pytest.mark.parametrize("prelim, midterm, finals", [
    (-1, 80, 80),
    (101, 80, 80),
    (80, -1, 80),
    (80, 101, 80),
    (80, 80, -1),
    (80, 80, 101),
])
def test_invalid_scores(prelim, midterm, finals):
    with pytest.raises(ValueError):
        compute_final_grade(prelim, midterm, finals)

# ---------------------------------------------------------------------
# TODO 5 (optional) – ROUNDING
#   The result is rounded to 2 decimals. Find inputs that prove it.
# ---------------------------------------------------------------------
def test_round_to_two_decimals():
    result = compute_final_grade(80.03, 80, 80)
    assert result == pytest.approx(80.01)