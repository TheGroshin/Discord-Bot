import discord
from discord.ext import commands

class NewDropsCommands(commands.Cogs):
    def __init__(self, bot):
        self.bot = bot

    # Pokemon drop announcement command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def pokemon_drop(self, ctx):
        await ctx.message.delete()
        await ctx.send(f"""
                    <@&1496662957554270250> :rotating_light: Fresh product coming in hot! :rotating_light:
                       
                    Pokemon Trainers it's time :eyes:
                       
                    :man_mage: Now in store
                    :package: Limited availability - First come, first served
                    :boom: Don't miss out
                    """)
        
    # MTG drop announcement command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def mtg_drop(self, ctx):
        await ctx.message.delete()
        await ctx.send(f"""
                    <@&1496665473767706758> :rotating_light: Fresh product coming in hot! :rotating_light:
                       
                    Magic Players it's time :eyes:
                       
                    :man_mage: Now in store
                    :package: Limited availability - First come, first served
                    :boom: Don't miss out
                    """)
        
    # One Piece drop announcement command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def onepiece_drop(self, ctx):
        await ctx.message.delete()
        await ctx.send(f"""
                    <@&1496665887103778927> :rotating_light: Fresh product coming in hot! :rotating_light:
                       
                    One Piece Collectors it's time :eyes:
                       
                    :man_mage: Now in store
                    :package: Limited availability - First come, first served
                    :boom: Don't miss out
                    """)
        
    # Dragon Ball drop announcement command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def dragonball_drop(self, ctx):
        await ctx.message.delete()
        await ctx.send(f"""
                    <@&1496666609731899453> :rotating_light: Fresh product coming in hot! :rotating_light:
                       
                    One Piece Collectors it's time :eyes:
                       
                    :man_mage: Now in store
                    :package: Limited availability - First come, first served
                    :boom: Don't miss out
                    """)
        
    # Union Arena drop announcement command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def unionarena_drop(self, ctx):
        await ctx.message.delete()
        await ctx.send(f"""
                    <@&1496666914326581519> :rotating_light: Fresh product coming in hot! :rotating_light:
                       
                    Union Arena Collectors it's time :eyes:
                       
                    :man_mage: Now in store
                    :package: Limited availability - First come, first served
                    :boom: Don't miss out
                    """)
        
    # Sports cards drop announcement command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def sports_drop(self, ctx):
        await ctx.message.delete()
        await ctx.send(f"""
                    <@&1496667331349188801> :rotating_light: Fresh product coming in hot! :rotating_light:
                       
                    Sports Cards Collectors it's time :eyes:
                       
                    :man_mage: Now in store
                    :package: Limited availability - First come, first served
                    :boom: Don't miss out
                    """)
        
    # Rifbound drop announcement command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def riftbound_drop(self, ctx):
        await ctx.message.delete()
        await ctx.send(f"""
                    <@&1501614047311691927> :rotating_light: Fresh product coming in hot! :rotating_light:
                       
                    Riftbound Collectors it's time :eyes:
                       
                    :man_mage: Now in store
                    :package: Limited availability - First come, first served
                    :boom: Don't miss out
                    """)
        
async def setup(bot):
    await bot.add_cog(NewDropsCommands(bot))