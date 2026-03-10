import pytest
from helpers.api_helpers import ApiSession


@pytest.fixture(scope="session")
def api_session():
    session = ApiSession()
    yield session
    session.close()
