import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
from discord.ui import View
import traceback

load_dotenv()

TOKEN = os.getenv('DISCORD_TOKEN')
DEVELOPER_ID = 123118024877146113

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True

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

    try:
        # Fetch the user by their ID
        user = await bot.fetch_user(DEVELOPER_ID)
        
        # Send the DM
        await user.send("I have successfully rebooted and am now online! Please resend all needed button messages!")
        print("Reboot message sent successfully.")
    except discord.HTTPException as e:
        print(f"Failed to send DM: {e}")

# Bot commands list
@bot.command()
@commands.has_role(1464816337267200112)
async def commands_list(ctx):
    await ctx.message.delete()
    await ctx.send('''Available commands: 
        !send_schedule, !echo, !echo_link "link" "msg to add to clickable area"
        Limitless [!check_role, !round_amt, !round1, !round2, !round3, !round4, !round5, !round6, !round7, !round8, !round9, !round10],
        Limitless Top Cut [!topcut, !topcut_begin, !topcut_round "number", !topcut_final]
        Preorders [!preorder_mtg "link", !preorder_pokemon "link", !preorder_onepiece "link", !preorder_dragonball "link", !preorder_unionarena "link", !preorder_sports "link", !preorder_riftbound] 
        Role Assignment [!send_competitor_role_msg, !send_collector_role_msg]
        New Drops [!pokemon_drop, !mtg_drop, !onepiece_drop, !dragonball_drop, !unionarena_drop, !sports_drop, !riftbound_drop]
                   ''')

# Bot shutdown command
@bot.command()
@commands.has_permissions(administrator=True)
async def shutdown(ctx):
    await ctx.message.delete()
    await ctx.send('Shutting down...')
    await bot.close()

# Bot reload extensions command
@bot.command()
@commands.has_permissions(administrator=True)
async def reload(ctx, extension):
    await ctx.message.delete()
    try:
        await bot.reload_extension(f'cogs.{extension}')
        await ctx.send(f'Reloaded cog: {extension}')
    except Exception as e:
        await ctx.send(f'Error reloading cog: {e}')

# Bot unload extensions command
@bot.command()
@commands.has_permissions(administrator=True)
async def unload(ctx, extension):
    try:
        await bot.unload_extension(f'cogs.{extension}')
        await ctx.send(f'Successfully unloaded: {extension}')
    except Exception as e:
        await ctx.send(f'Error unloading {extension}: {e}')

# Bot error message
@bot.event
async def on_command_error(ctx, error):

    # Fetch the user object
    user = await bot.fetch_user(DEVELOPER_ID)
    
    # Format the error message
    error_message = f"An error occurred in command: `{ctx.command}`\n```py\n{error}\n```"
    
    # Send the DM
    try:
        await user.send(error_message)
    except discord.Forbidden:
        print("Could not send DM to developer (DMs are closed).")
    
    # Still print the error to your console for local debugging
    raise error

bot.run(TOKEN)