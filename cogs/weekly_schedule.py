import discord
from discord.ext import commands

class WeeklySchedule(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.commands
    @commands.has_role(1464816337267200112)
    async def send_schedule(self, ctx, tues="Nothing strange here", wed="Nothing strange here", thurs="Nothing strange here",
                            fri="Nothing strange here", sat="Nothing strange here", sun="Nothing strange here"):
        await ctx.message.delete()
        await ctx.send(f"""
Heads up @everyone! Here's our in store schedule for the week!
Monday - Closed
Tuesday - {tues}
Wednesday - {wed}
Thursday - {thurs}
Friday - {fri}
Saturday - {sat}
Sunday - {sun}
""")
        
async def setup(bot):
    await bot.add_cog(WeeklySchedule(bot))