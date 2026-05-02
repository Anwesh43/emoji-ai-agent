from pydantic_ai import Agent 
from tools.emoji_tools import getEmojiCategories, getEmojiGroups, getAllEmojisForGroup, getSimilarEmojis, queryEmoji
from prompts.emoji_prompt import EMOJI_SYSTEM_PROMPT
from dotenv import load_dotenv 
load_dotenv()

agent = Agent(
    tools = [getEmojiCategories, getEmojiGroups, getAllEmojisForGroup, getSimilarEmojis, queryEmoji],
    system_prompt = EMOJI_SYSTEM_PROMPT,
    model = "openai:gpt-5.1"
)

async def analyseSentiment(query : str):
    async with agent.run_stream(query) as result:
        async for token in result.stream_text(delta=True):
            print(token, end = "")
        
