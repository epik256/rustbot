import discord
from discord.ext import tasks, commands
from dotenv import load_dotenv
from keep_alive import keep_alive
import aiohttp
import os
import asyncio

intents = discord.Intents.default()
intents.members = True
intents.presences = True

client = commands.Bot(command_prefix='!', intents=intents)


@client.event
async def on_ready():
    print(f'Bot is online: {client.user}')
    update_status.start()


@tasks.loop(seconds=60)
async def update_status():
    server_id = '11378166'  # Rusty Moose EU Monthly
    url = f'https://api.battlemetrics.com/servers/{server_id}'
    headers = {
        'User-Agent':
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    retries = 3
    for attempt in range(retries):
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers=headers,
                                       timeout=30) as response:
                    if response.status == 200:
                        data = await response.json()
                        attrs = data['data']['attributes']
                        details = attrs.get('details', {})
                        queued = details.get('rust_queued_players', 0)
                        players = attrs.get('players', 0)
                        max_players = attrs.get('maxPlayers', 0)
                        status = attrs.get('status', 'offline')

                        if status == 'online':
                            if queued > 0:
                                activity_text = f'{players}/{max_players} ({queued})'
                            else:
                                activity_text = f'{players}/{max_players}'
                            await client.change_presence(activity=discord.CustomActivity(
                                name=f'🟢 {activity_text}'))

                        else:
                            await client.change_presence(activity=discord.CustomActivity(
                                name='🔴 Offline'))

                        return  # Success!
                    else:
                        print(f'Bad response status: {response.status}')
        except asyncio.TimeoutError:
            print(f'Timeout on attempt {attempt + 1}/{retries}. Retrying...')
            await asyncio.sleep(5 * (attempt + 1))
        except Exception as e:
            print(f'Error on attempt {attempt + 1}: {e}')
            await asyncio.sleep(5 * (attempt + 1))

    print('All retries failed. Server status set to offline.')
    await client.change_presence(activity=discord.Game(
        name='Server Offline (Check Later)'))
load_dotenv()
token = os.getenv('TOKEN')
keep_alive()
client.run(token)






