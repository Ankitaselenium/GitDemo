import pytest


@pytest.fixture(scope="function") # This code will be running everytime before every tests runs
def preSetupWork():
    print("I setup browser instance")


