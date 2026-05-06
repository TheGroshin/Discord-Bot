import discord
from discord.ext import commands

class PreorderCommands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # Pokemon preorder announcement command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def preorder_pokemon(self, ctx, link: str):
        await ctx.message.delete()
        await ctx.send(f'''
                   <@&1496662957554270250> :rotating_light: NEW SET PRE-ORDERS ARE LIVE! :rotating_light:
                   
                   Pokemon Trainers it's time :eyes:

                   :man_mage: Secure your packs early
                   :package: Limited availability - First come, first served
                   :boom: Don't miss out on release day hype

                   :point_right: Follow the link to pre-order now: {link}
                   ''')
        
    # MTG preorder announcement command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def preorder_mtg(self, ctx, link: str):
        await ctx.message.delete()
        await ctx.send(f'''
                   <@&1496665473767706758> :rotating_light: NEW SET PRE-ORDERS ARE LIVE! :rotating_light:
                   
                   Magic Players it's time :eyes:

                   :man_mage: Secure your packs early
                   :package: Limited availability - First come, first served
                   :boom: Don't miss out on release day hype

                   :point_right: Follow the link to pre-order now: {link}
                   ''')

    # Once Piece preorder announcement command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def preorder_onepiece(self, ctx, link: str):
        await ctx.message.delete()
        await ctx.send(f'''
                   <@&1496665887103778927> :rotating_light: NEW SET PRE-ORDERS ARE LIVE! :rotating_light:
                   
                   One Piece Collectors it's time :eyes:

                   :man_mage: Secure your packs early
                   :package: Limited availability - First come, first served
                   :boom: Don't miss out on release day hype

                   :point_right: Follow the link to pre-order now: {link}
                   ''')
        
    # Dragon Ball preorder announcement command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def preorder_dragonball(self, ctx, link: str):
        await ctx.message.delete()
        await ctx.send(f'''
                   <@&1496666609731899453> :rotating_light: NEW SET PRE-ORDERS ARE LIVE! :rotating_light:
                   
                   Dragon Ball Collectors it's time :eyes:

                   :man_mage: Secure your packs early
                   :package: Limited availability - First come, first served
                   :boom: Don't miss out on release day hype

                   :point_right: Follow the link to pre-order now: {link}
                   ''')

    # Union Arena preorder announcement command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def preorder_unionarena(self, ctx, link: str):
        await ctx.message.delete()
        await ctx.send(f'''
                   <@&1496666914326581519> :rotating_light: NEW SET PRE-ORDERS ARE LIVE! :rotating_light:
                   
                   Union Arena Collectors it's time :eyes:

                   :man_mage: Secure your packs early
                   :package: Limited availability - First come, first served
                   :boom: Don't miss out on release day hype

                   :point_right: Follow the link to pre-order now: {link}
                   ''')
        
    # Sports cards preorder announcement command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def preorder_sports(self, ctx, link: str):
        await ctx.message.delete()
        await ctx.send(f'''
                   <@&1496667331349188801> :rotating_light: NEW SET PRE-ORDERS ARE LIVE! :rotating_light:
                   
                   Sports Cards Collectors it's time :eyes:

                   :man_mage: Secure your packs early
                   :package: Limited availability - First come, first served
                   :boom: Don't miss out on release day hype

                   :point_right: Follow the link to pre-order now: {link}
                   ''')
        
    # Riftbound preorder announcement command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def preorder_riftbound(self, ctx, link: str):
        await ctx.message.delete()
        await ctx.send(f'''
                   <@&1501614047311691927> :rotating_light: NEW SET PRE-ORDERS ARE LIVE! :rotating_light:
                   
                   Riftbound Collectors it's time :eyes:

                   :man_mage: Secure your packs early
                   :package: Limited availability - First come, first served
                   :boom: Don't miss out on release day hype

                   :point_right: Follow the link to pre-order now: {link}
                   ''')

async def setup(bot):
    await bot.add_cog(PreorderCommands(bot))