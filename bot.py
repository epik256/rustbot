
import discord
import random
import os
from dotenv import load_dotenv
from discord.ext import tasks

intents = discord.Intents.default()
intents.message_content = True # Optional: Ensure we get message content properly

client = discord.Client(intents=intents)


# --- 1. The New Function: Handles Input and Replying ---
async def send_greeting(message):
    """
    Checks what the user sent and sends a reply to them.
    Example: If they type '/help', it replies with help text.
    """
    # Check if the message starts with a slash (command format)
    content = message.content.lower()

    if content.startswith("/"):
        # Determine what command was sent
        command_type = content.split()[0].lower()

        if command_type == "/help":
            await message.channel.send(
                f"Commands available: \n* `/help` - Show commands\n* `/random` - Give a random number"
            )
        elif command_type == "/yams":
            # Send your own bot status (e.g., check if activity is online)
            await message.channel.send("Oi hughie frutigero yams at 90 o'clock")

    else:
        # If it doesn't start with /, maybe just reply to "hello" or similar?
        # Or simply log the input.
        # Here we treat anything else as a random interaction check if you want:
        pass

# --- 2. The Event Listener ---
@client.event
async def on_ready():
    print(f'Bot is online: {client.user}')

    # Ensure tasks and listeners start up
    update_status.start()

    # Check the message event setup (optional check, but ensures we can send messages)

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


# --- 3. The Message Listener Event Handler ---
@client.event
async def on_message(message):
    # Check if the message is not from the bot itself (prevent spam)
    if message.author == client.user:
        return

    # Call your new function to check and reply based on input
    send_greeting(message)


# ... Load Env and Run Code ...
load_dotenv()
token = os.getenv('TOKEN')

if not token:
    raise ValueError('Missing Discord bot token!')

client.run(token)
