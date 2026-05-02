from services.emoji_service import EmojiService

emojiService = EmojiService()

def getEmojiCategories():
    print("calling getEmojiCategories tool")
    return emojiService.getEmojiCategories()

def getEmojiGroups():
    print("Calling getEmojiGroups tool")
    return emojiService.getEmojiGroups()

def getAllEmojisForGroup(groupName : str):
    print(f"Calling getAllEmojisForGroup tool {groupName}")
    return emojiService.getAllEmojisForGroup(groupName=groupName)

def getSimilarEmojis(emoji : str):
    print(f"Calling getSimilarEmojis tool with {emoji}")
    return emojiService.getSimilarEmojis(emoji=emoji)

def queryEmoji(query : str):
    print(f"Calling queryEmoji tool with {query}")
    return emojiService.queryEmoji(query=query)


