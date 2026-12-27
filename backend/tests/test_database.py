from src.persistence.database import database_ready


def test_local_database_is_ready():
    assert database_ready() is True
