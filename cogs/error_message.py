import discord
from discord.ext import commands

class MyCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # Local error handler for this cog
    async def cog_command_error(self, ctx, error):
        # 1. Replace with your actual Discord User ID
        dev_id = 123118024877146113
        
        # 2. Fetch the user object (API call)
        dev_user = await self.bot.fetch_user(dev_id)
        
        # 3. Send the DM with error details
        if dev_user:
            await dev_user.send(f"⚠️ **Error in {ctx.command}**\n```py\n{error}\n```")
        
        # Optional: Log to console or reply to the user who triggered it
        print(f"Error handled: {error}")
        await ctx.send("An error occurred. The developer has been notified.")

async def setup(bot):
    await bot.add_cog(MyCog(bot))
