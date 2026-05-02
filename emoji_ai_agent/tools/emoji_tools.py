from services.emoji_service import EmojiService

emojiService = EmojiService()

def getEmojiCategories(self):
    return emojiService.getEmojiCategories()

def getEmojiGroups(self):
    return emojiService.getEmojiGroups()

def getAllEmojisForGroup(self, groupName : str):
    return emojiService.getAllEmojisForGroup(groupName=groupName)

def getSimilarEmojis(self, emoji : str):
    return emojiService.getSimilarEmojis(emoji=emoji)

def queryEmoji(self, query : str):
    return emojiService.queryEmoji(query=query)


