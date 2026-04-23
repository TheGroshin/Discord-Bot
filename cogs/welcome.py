import discord
from discord.ext import commands

class Welcome(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member):
        channel = self.bot.get_channel(1483863353557520528) 
        
        if channel:
            await channel.send(f"Welcome to the server, {member.mention}!")
            await channel.send("Don't forget to go to the get roles channel to receive the appropriate notifications!")

async def setup(bot):
    await bot.add_cog(Welcome(bot))