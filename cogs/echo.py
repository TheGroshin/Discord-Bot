import discord
from discord.ext import commands

class EchoCommands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # Echo command without link
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def echo(self, ctx, *, message):
        await ctx.send(message)
        await ctx.message.delete()

    # Echo command with clickable link
    @ commands.command()
    @commands.has_role(1464816337267200112)
    async def echo_link(self, ctx, link: str, *, description: str):
        embed = discord.Embed(
            title="TheDugOut",
            url=link,
            description=description,
            color=discord.Color.blue()
        )
        await ctx.send(embed=embed)
        await ctx.message.delete()

async def setup(bot):
    await bot.add_cog(EchoCommands(bot))