import discord
from discord.ext import commands

class LimitlessCommands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    @commands.has_role(1464816337267200112)
    async def checkrole(self, ctx):
        await ctx.message.delete()
        await ctx.send(f'''@everyone Please check your roles and ensure you have "competitor" 
                   to receive discord pings when rounds begin!''')
        
    # Round 1 pairings command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def round1(self,ctx):
        await ctx.message.delete()
        await ctx.send(f'<@&1487133233777869004> Round 1 pairings are up!')

    # Round 2 pairings command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def round2(self,ctx):
        await ctx.message.delete()
        await ctx.send(f'<@&1487133233777869004> Round 2 pairings are up!')

    # Round 3 pairings command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def round3(self,ctx):
        await ctx.message.delete()
        await ctx.send(f'<@&1487133233777869004> Round 3 pairings are up!')

    # Round 4 pairings command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def round4(self,ctx):
        await ctx.message.delete()
        await ctx.send(f'<@&1487133233777869004> Round 4 pairings are up!')

    # Round 5 pairings command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def round5(self,ctx):
        await ctx.message.delete()
        await ctx.send(f'<@&1487133233777869004> Round 5 pairings are up!')

async def setup(bot):
    await bot.add_cog(LimitlessCommands(bot))