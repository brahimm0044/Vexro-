import os
import stoat

client = stoat.Client()

@client.on(stoat.MessageCreateEvent)
async def on_message(event):
    if event.author.bot:
        return

    msg = event.message.content.lower().strip()

    if msg == "السلام عليكم":
        await event.message.channel.send("🌸 𝒲𝒶𝒸𝒶𝓁𝒶𝓎𝓀𝓊𝓂 𝒜𝓈𝓈𝒶𝓁𝒶𝓂 𝓌𝒶 𝑅𝒶𝒽𝓂𝒶𝓉𝓊𝓁𝓁𝒶𝒽𝒾 𝓌𝒶 𝐵𝒶𝓇𝒶𝓀𝒶𝓉𝓊𝒽 🌸")

    elif msg in ["hi", "hello", "hey"]:
        await event.message.channel.send("👋 Hello! Welcome to the server ❤️")

client.run(os.getenv("TOKEN"))