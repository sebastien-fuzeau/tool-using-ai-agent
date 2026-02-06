import os
import pytest


@pytest.fixture(scope="session", autouse=True)
def force_mock_mode():
    os.environ["LLM_MODE"] = "mock"
    yield
    os.environ.pop("LLM_MODE", None)
