from agents.emoji_agent import analyseSentiment
import asyncio 
import sys 

if __name__ == "__main__" and len(sys.argv) >= 2:
    prompt = sys.argv[1:]
    asyncio.run(analyseSentiment(prompt))

