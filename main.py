import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

# carregar .env local
load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("GUILD_ID")

if not TOKEN:
    raise ValueError("❌ DISCORD_TOKEN não definido!")

if not GUILD_ID:
    raise ValueError("❌ GUILD_ID não definido!")

GUILD_ID = int(GUILD_ID)

intents = discord.Intents.all()

bot = commands.Bot(
    command_prefix="!",
    intents=intents,
    help_command=None
)

# importar painel separado
from panel import start_panel

@bot.event
async def on_ready():
    print(f"✅ Logado como {bot.user}")

    guild = bot.get_guild(GUILD_ID)

    if not guild:
        print("❌ Servidor não encontrado!")
        return

    print(f"🌐 Conectado ao servidor: {guild.name}")

    # iniciar painel
    bot.loop.create_task(start_panel(bot, guild))


def main():
    try:
        bot.run(TOKEN)
    except Exception as e:
        print("❌ Erro ao iniciar:", e)


if __name__ == "__main__":
    main()
