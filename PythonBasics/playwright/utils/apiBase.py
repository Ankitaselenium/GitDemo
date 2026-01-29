from playwright.sync_api import Playwright

ordersPayload = {"orders": [{"country": "India", "productOrderedId": "6960eac0c941646b7a8b3e68"}]}
class APIUtils:

    #To get token to pass in the post data
    def getToken(self,playwright:Playwright):
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post("/api/ecom/auth/login", data= {"userEmail": "ankitashrestha1995@gmail.com", "userPassword": "Ankita@123#"})
        #Checking status code
        assert response.ok

        #Priniting the complete JSON file
        print(response.json())
        responseBody = response.json()
        #Capturing the token from the JSON body
        return responseBody["token"]

    #Creating class methods
    def createOrder(self,playwright: Playwright):
        #call getToken() method inside this
        token = self.getToken(playwright)
        #Request is a property which helps to make API calls
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        #.post because it's a post API call where you have to provide URl, data i.e. request body ,auth token and content type
        response = api_request_context.post("/api/ecom/order/create-order",
                                            data=ordersPayload,
                                            headers={"Authorization": token, "Content-Type": "application/json"})
        print(response.json())
        response_body = response.json()
        # Fetch order id
        orderId = response_body["orders"][0]
        return orderId