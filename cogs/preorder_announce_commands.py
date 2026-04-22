import discord
from discord.ext import commands

class PreorderCommands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # MTG preorder announcement command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def preorder_mtg(self, ctx, link: str):
        await ctx.message.delete()
        await ctx.send(f'''
                   @everyone :rotating_light: NEW SET PRE-ORDERS ARE LIVE! :rotating_light:
                   
                   Magic Players it's time :eyes:

                   :man_mage: Secure your packs early
                   :package: Limited availability - First come, first served
                   :boom: Don't miss out on release day hype

                   :point_right: Follow the link to pre-order now: {link}
                   ''')

    # Pokemon preorder announcement command
    @commands.command()
    @commands.has_role(1464816337267200112)
    async def preorder_pokemon(self, ctx, link: str):
        await ctx.message.delete()
        await ctx.send(f'''
                   @everyone :rotating_light: NEW SET PRE-ORDERS ARE LIVE! :rotating_light:
                   
                   Pokemon Trainers it's time :eyes:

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
                   @everyone :rotating_light: NEW SET PRE-ORDERS ARE LIVE! :rotating_light:
                   
                   One Piece Collectors it's time :eyes:

                   :man_mage: Secure your packs early
                   :package: Limited availability - First come, first served
                   :boom: Don't miss out on release day hype

                   :point_right: Follow the link to pre-order now: {link}
                   ''')

async def setup(bot):
    await bot.add_cog(PreorderCommands(bot))