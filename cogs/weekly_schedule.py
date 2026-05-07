import discord
from discord.ext import commands
import asyncio

class WeeklySchedule(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    @commands.has_role(1464816337267200112)
    async def send_schedule(self, ctx):
        await ctx.message.delete()
        """Sequential setup: !send_schedule (skips to defaults if no input)"""
        
        def check(m):
            return m.author == ctx.author and m.channel == ctx.channel

        # Default values
        tues = "Nothing strange here"
        wed = "Nothing strange here"
        thurs = "Nothing strange here"
        fri = "Nothing strange here"
        sat = "Nothing strange here"
        sun = "Nothing strange here"

        await ctx.send("Enter Tuesday events (or 'skip' to use default):", delete_after=10.0)
        try:
            msg1 = await self.bot.wait_for('message', check=check, timeout=30.0)
            if msg1.content.lower() != 'skip':
                tues = msg1.content
        except asyncio.TimeoutError:
            await ctx.send("Timed out, using default msg.", delete_after=5.0)

        await ctx.send("Enter Wednesday events (or 'skip' to use default):", delete_after=10.0)
        try:
            msg2 = await self.bot.wait_for('message', check=check, timeout=30.0)
            if msg2.content.lower() != 'skip':
                wed = msg2.content
        except asyncio.TimeoutError:
            await ctx.send("Timed out, using default msg.", delete_after=5.0)

        await ctx.send("Enter Thursday events (or 'skip' to use default):", delete_after=10.0)
        try:
            msg3 = await self.bot.wait_for('message', check=check, timeout=30.0)
            if msg3.content.lower() != 'skip':
                thurs = msg3.content
        except asyncio.TimeoutError:
            await ctx.send("Timed out, using default msg.", delete_after=5.0)

        await ctx.send("Enter Friday events (or 'skip' to use default):", delete_after=10.0)
        try:
            msg4 = await self.bot.wait_for('message', check=check, timeout=30.0)
            if msg4.content.lower() != 'skip':
                fri = msg4.content
        except asyncio.TimeoutError:
            await ctx.send("Timed out, using default msg.", delete_after=5.0)

        await ctx.send("Enter Saturday events (or 'skip' to use default):", delete_after=10.0)
        try:
            msg5 = await self.bot.wait_for('message', check=check, timeout=30.0)
            if msg5.content.lower() != 'skip':
                sat = msg5.content
        except asyncio.TimeoutError:
            await ctx.send("Timed out, using default msg.", delete_after=5.0)

        await ctx.send("Enter Sunday events (or 'skip' to use default):", delete_after=10.0)
        try:
            msg6 = await self.bot.wait_for('message', check=check, timeout=30.0)
            if msg6.content.lower() != 'skip':
                sun = msg6.content
        except asyncio.TimeoutError:
            await ctx.send("Timed out, using default msg.", delete_after=5.0)

        await ctx.send(f"""
                    @Everyone Here's our weekly in-store schedule!
                    Monday - Closed
                    Tuesday - {tues}
                    Wednesday - {wed}
                    Thursday - {thurs}
                    Friday - {fri}
                    Saturday - {sat}
                    Sunday - {sun}
                    """)
        
        await msg1.delete()
        await msg2.delete()
        await msg3.delete()
        await msg4.delete()
        await msg5.delete()
        await msg6.delete()

async def setup(bot):
    await bot.add_cog(WeeklySchedule(bot))