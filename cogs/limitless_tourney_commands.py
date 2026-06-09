import discord
from discord.ext import commands

class LimitlessCommands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.announcement_channel = 1465753501282865286
        self.pairings_channel = 1485730848966709320

    # Role check
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def check_role(self, ctx):
        channel = self.bot.get_channel(self.announcement_channel)

        await ctx.message.delete()
        await channel.send(f'''@everyone Please check your roles and ensure you have "competitor" 
                   to receive discord pings when rounds begin!''')
        
    # Amount of rounds
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def round_amt(self, ctx, *, message: str = "5"):
        channel = self.bot.get_channel(self.announcement_channel)

        await channel.send(f"The tournament today will have {message} rounds.")
        await ctx.message.delete()
        
    # Round 1 pairings command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def round1(self, ctx):
        channel = self.bot.get_channel(self.pairings_channel)

        await ctx.message.delete()
        await channel.send(f'<@&1487133233777869004> Round 1 pairings are up!')

    # Round 2 pairings command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def round2(self, ctx):
        channel = self.bot.get_channel(self.pairings_channel)

        await ctx.message.delete()
        await channel.send(f'<@&1487133233777869004> Round 2 pairings are up!')

    # Round 3 pairings command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def round3(self, ctx):
        channel = self.bot.get_channel(self.pairings_channel)

        await ctx.message.delete()
        await channel.send(f'<@&1487133233777869004> Round 3 pairings are up!')

    # Round 4 pairings command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def round4(self, ctx):
        channel = self.bot.get_channel(self.pairings_channel)

        await ctx.message.delete()
        await channel.send(f'<@&1487133233777869004> Round 4 pairings are up!')

    # Round 5 pairings command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def round5(self, ctx):
        channel = self.bot.get_channel(self.pairings_channel)

        await ctx.message.delete()
        await channel.send(f'<@&1487133233777869004> Round 5 pairings are up!')

    # Round 6 pairings command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def round6(self, ctx):
        channel = self.bot.get_channel(self.pairings_channel)

        await ctx.message.delete()
        await channel.send(f'<@&1487133233777869004> Round 6 pairings are up!')

    # Round 7 pairings command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def round7(self, ctx):
        channel = self.bot.get_channel(self.pairings_channel)

        await ctx.message.delete()
        await channel.send(f'<@&1487133233777869004> Round 7 pairings are up!')

    # Round 8 pairings command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def round8(self, ctx):
        channel = self.bot.get_channel(self.pairings_channel)

        await ctx.delete.message()
        await channel.send(f'<@&1487133233777869004> Round 8 pairings are up!')

    # Round 9 pairings command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def round9(self, ctx):
        channel = self.bot.get_channel(self.pairings_channel)

        await ctx.delete.message()
        await channel.send(f'<@&1487133233777869004> Round 9 pairings are up!')

    # Round 10 pairings command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def round10(self, ctx):
        channel = self.bot.get_channel(self.pairings_channel)

        await ctx.delete.message()
        await channel.send(f'<@&1487133233777869004> Round 10 pairings are up!')

async def setup(bot):
    await bot.add_cog(LimitlessCommands(bot))