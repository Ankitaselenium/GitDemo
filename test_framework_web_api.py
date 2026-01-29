import json

import pytest
from playwright.sync_api import Playwright

from pageObjects.login import LoginPage
from utils.apiBaseFramework import APIUtils

#JSON file --> util --> access into test
with open('data/credentials.json') as f:
    test_data = json.load(f)
    print(test_data)
    user_credentials_list = test_data['user_credentials']

@pytest.mark.smoke
@pytest.mark.parametrize('user_credentials', user_credentials_list)
def test_e2e_web_api(playwright: Playwright, browserInstance, user_credentials):
    userName = user_credentials["userEmail"]
    password = user_credentials["userPassword"]

   # Create order and then grab order id
    #Calling APIUtils class from apiBase.py to hit the API
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_credentials)

    #login
    #Creating object of login.py class to call the login steps in common file
    loginPage = LoginPage(browserInstance)
    loginPage.navigate()
    dashboardPage = loginPage.login(userName, password)

    #DashBoard Page
    orderHistoryPage = dashboardPage.selectOrdersNavLink()
    orderDetailsPage = orderHistoryPage.selectOrder(orderId)
    orderDetailsPage.verifyOrderMessage()



