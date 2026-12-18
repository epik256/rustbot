
import discord
import random
import os
from discord.ext import tasks
from dotenv import load_dotenv

intents = discord.Intents.default()

client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f'Bot is online: {client.user}')
    if not update_status.is_running():
        update_status.start()


@tasks.loop(seconds=60)
async def update_status():
    x = random.randint(1, 100)

    if x == 67:
        activity_text = 'You are GAY'
    else:
        activity_text = str(x)

    await client.change_presence(
        activity=discord.CustomActivity(
            name=f'🟢 {activity_text}'
        )
    )


load_dotenv()
token = os.getenv('TOKEN')

if not token:
    raise ValueError('Missing Discord bot token!')

client.run(token)






