import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))  # ID de ton serveur
WELCOME_CHANNEL_ID = int(os.getenv("WELCOME_CHANNEL_ID"))  # ID du salon bienvenue

intents = discord.Intents.default()
intents.members = True  # nécessaire pour détecter les nouveaux membres

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user} est connecté !")

@bot.event
async def on_member_join(member):
    guild = bot.get_guild(GUILD_ID)
    channel = guild.get_channel(WELCOME_CHANNEL_ID)

    if channel:
        await channel.send(
            f"🎉 Bienvenue {member.mention} sur **{guild.name}** !\n"
            "📜 N'oublie pas de lire les [règles](https://discord.com) et de choisir tes rôles !"
        )

bot.run(TOKEN)
