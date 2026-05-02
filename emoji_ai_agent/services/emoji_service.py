from services.base_http_client import BaseHTTPClient
import os 
from dotenv import load_dotenv 

load_dotenv()

class EmojiService:
    def __init__(self):
        self.client = BaseHTTPClient(os.environ["EMOJI_BASE_URL"])
    
    def getEmojiCategories(self):
        return self.client.getCall("categories")

    def getEmojiGroups(self):
        return self.client.getCall("groups")

    def getAllEmojisForGroup(self, groupName : str):
        return self.client.getCall(f"all/group/{groupName}")
    
    def getSimilarEmojis(self, emoji : str):
        return self.client.getCall(f"similar/{emoji}")
    
    def queryEmoji(self, query : str):
        return self.client.getCall(f"search?q={query}")
    
