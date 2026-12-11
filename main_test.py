"""Unit tests for the chess clock."""


def test_chessclock_exists():
    """
    The function chessclock exists. The test does not check if it works correctly.
    """
    from main import chessclock  # pylint: disable=import-outside-toplevel
    assert callable(chessclock), 'The function chessclock is not implemented.'
