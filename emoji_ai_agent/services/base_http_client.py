import requests 

class BaseHTTPClient:
    def __init__(self, baseURL : str):
        self.baseURL = baseURL 

    def getCall(self, endpoint : str):
        url = f"{self.baseURL}/{endpoint}"
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    