from unittest import skip

import pytest


@pytest.fixture(scope="function") # This code will be running everytime before every tests runs
def preWork():
    print("I setup browser instance")
    return "fail"

@pytest.mark.smoke #This is used when you want to run cases with specific tag eg: smoke . Syntax is @pytest.mark.smoke
def test_firstCheck(preWork):
    print("This is the first test")
    assert preWork == "fail"

@pytest.mark.skip # This will skip the tc from running
def test_SecondCheck(preWork):
    print("This is the second test")

#@pytest.fixture(scope="module")  # This code will be run only once before all the entire tests in file
#def preWork():
 #   print("I setup browser instance")