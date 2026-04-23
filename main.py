import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name}')

    try:
        for cog in os.listdir('./cogs'):
            if cog.endswith('.py'):
                await bot.load_extension(f'cogs.{cog[:-3]}')
                print(f'Loaded cog: {cog}')
    except Exception as e:
        print(f'Error loading cogs: {e}')

# Bot commands list
@bot.command()
@commands.has_role(1464816337267200112)
async def commands_list(ctx):
    await ctx.message.delete()
    await ctx.send('''Available commands: !ping, !checkrole, !round1, !round2, !round3, !round4, !round5,
                    '!preorder_mtg "link", !preorder_pokemon "link", !preorder_onepiece "link", 
                   !preorder_dragonball "link", !preorder_unionarena "link", preorder_sports "link"
                   ''')

# Bot shutdown command
@bot.command()
@commands.has_permissions(administrator=True)
async def shutdown(ctx):
    await ctx.send('Shutting down...')
    await bot.close()

# Bot reload extensions command
@bot.command()
@commands.has_permissions(administrator=True)
async def reload(ctx, extension):
    try:
        await bot.reload_extension(f'cogs.{extension}')
        await ctx.send(f'Reloaded cog: {extension}')
    except Exception as e:
        await ctx.send(f'Error reloading cog: {e}')

bot.run(TOKEN)