import discord

# Read token from file


# Create an instance of the Client
client = discord.Client()
# Event handler for when the bot has connected to the server
@client.event

async def on_ready():
   print(f'We have logged in as {client.user}')

# Event handler for when a message is sent in the server
@client.event
async def on_message(message):
   # Check if the message is from the bot itself to avoid infinite loop
   if message.author == client.user:
       return
   # Check if the message content is "!hello"
   if message.content == '!hello':
       # Send a message back to the channel
       await message.channel.send('Hello!')
# Run the bot with the token
client.run(BotToken)