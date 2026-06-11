import discord
from discord.ext import commands
from discord import ui

class CompetitorRoleButtons(ui.View):
    def __init__(self):
        super().__init__(timeout=None) # timeout=None makes buttons persistent

    @ui.button(label="Ptcgl Competitor", style=discord.ButtonStyle.blurple, custom_id="ptcgl_competitor")
    async def ptcgl_competitor(self, interaction: discord.Interaction, button: ui.Button):
        role_id = 1487133233777869004  # Replace with actual Role ID
        role = interaction.guild.get_role(role_id)
        
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"Removed from {role.name}", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"Added to {role.name}", ephemeral=True)

    @ui.button(label="Play! Pokemon Competitor", style=discord.ButtonStyle.danger, custom_id="play_pokemon_competitor")
    async def ptcgl_competitor(self, interaction: discord.Interaction, button: ui.Button):
        role_id = 1514390349135614062  # Replace with actual Role ID
        role = interaction.guild.get_role(role_id)
        
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"Removed from {role.name}", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"Added to {role.name}", ephemeral=True)

    @ui.button(label="MTG TCG Competitor", style=discord.ButtonStyle.success, custom_id="mtg_tcg_competitor")
    async def ptcgl_competitor(self, interaction: discord.Interaction, button: ui.Button):
        role_id = 1514493855557488791  # Replace with actual Role ID
        role = interaction.guild.get_role(role_id)
        
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"Removed from {role.name}", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"Added to {role.name}", ephemeral=True)

    @ui.button(label="One Piece TCG Competitor", style=discord.ButtonStyle.grey, custom_id="one_piece_tcg_competitor")
    async def ptcgl_competitor(self, interaction: discord.Interaction, button: ui.Button):
        role_id = 1514494406500024470  # Replace with actual Role ID
        role = interaction.guild.get_role(role_id)
        
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"Removed from {role.name}", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"Added to {role.name}", ephemeral=True)

    @ui.button(label="Dragon Ball TCG Competitor", style=discord.ButtonStyle.blurple, custom_id="dragon_ball_tcg_competitor")
    async def ptcgl_competitor(self, interaction: discord.Interaction, button: ui.Button):
        role_id = 1514494780032421930  # Replace with actual Role ID
        role = interaction.guild.get_role(role_id)
        
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"Removed from {role.name}", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"Added to {role.name}", ephemeral=True)

    @ui.button(label="Riftbound TCG Competitor", style=discord.ButtonStyle.danger, custom_id="riftbound_tcg_competitor")
    async def ptcgl_competitor(self, interaction: discord.Interaction, button: ui.Button):
        role_id = 1514495121196978309  # Replace with actual Role ID
        role = interaction.guild.get_role(role_id)
        
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"Removed from {role.name}", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"Added to {role.name}", ephemeral=True)

class CollectorRoleButtons(ui.View):
    def __init__(self):
        super().__init__(timeout=None) # timeout=None makes buttons persistent

    @ui.button(label="Pokemon", style=discord.ButtonStyle.blurple, custom_id="pokemon_collector")
    async def pokemon_collector(self, interaction: discord.Interaction, button: ui.Button):
        role_id = 1496662957554270250  # Replace with actual Role ID
        role = interaction.guild.get_role(role_id)
        
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"Removed from {role.name}", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"Added to {role.name}", ephemeral=True)

    @ui.button(label="MTG", style=discord.ButtonStyle.danger, custom_id="mtg_collector")
    async def mtg_collector(self, interaction: discord.Interaction, button: ui.Button):
        role_id = 1496665473767706758  # Replace with actual Role ID
        role = interaction.guild.get_role(role_id)
        
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"Removed from {role.name}", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"Added to {role.name}", ephemeral=True)

    @ui.button(label="One Piece", style=discord.ButtonStyle.success, custom_id="one_piece_collector")
    async def one_piece_collector(self, interaction: discord.Interaction, button: ui.Button):
        role_id = 1496665887103778927  # Replace with actual Role ID
        role = interaction.guild.get_role(role_id)
        
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"Removed from {role.name}", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"Added to {role.name}", ephemeral=True)

    @ui.button(label="Dragon Ball", style=discord.ButtonStyle.grey, custom_id="dragon_ball_collector")
    async def dragon_ball_collector(self, interaction: discord.Interaction, button: ui.Button):
        role_id = 1496666609731899453  # Replace with actual Role ID
        role = interaction.guild.get_role(role_id)
        
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"Removed from {role.name}", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"Added to {role.name}", ephemeral=True)

    @ui.button(label="Union Arena", style=discord.ButtonStyle.blurple, custom_id="union_arena_collector")
    async def union_arena_collector(self, interaction: discord.Interaction, button: ui.Button):
        role_id = 1496666914326581519  # Replace with actual Role ID
        role = interaction.guild.get_role(role_id)
        
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"Removed from {role.name}", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"Added to {role.name}", ephemeral=True)

    @ui.button(label="Sports Cards", style=discord.ButtonStyle.danger, custom_id="sports_cards_collector")
    async def sports_cards_collector(self, interaction: discord.Interaction, button: ui.Button):
        role_id = 1496667331349188801  # Replace with actual Role ID
        role = interaction.guild.get_role(role_id)
        
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"Removed from {role.name}", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"Added to {role.name}", ephemeral=True)
    
    @ui.button(label="Riftbound", style=discord.ButtonStyle.success, custom_id="riftbound_collector")
    async def riftbound_collector(self, interaction: discord.Interaction, button: ui.Button):
        role_id = 1501614047311691927  # Replace with actual Role ID
        role = interaction.guild.get_role(role_id)
        
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"Removed from {role.name}", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"Added to {role.name}", ephemeral=True)

# 2. Define the Cog
class RoleCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        # This makes the button persistent across bot restarts
        self.bot.add_view(CompetitorRoleButtons())
        self.bot.add_view(CollectorRoleButtons())

    @commands.command()
    @commands.has_permissions(manage_roles=True)
    async def send_competitor_role_msg(self, ctx):
        await ctx.message.delete()
        """Sends the message with the role button"""
        await ctx.send("Click the buttons below to join or leave your competitor roles!", view=CompetitorRoleButtons())

    @commands.command()
    @commands.has_permissions(manage_roles=True)
    async def send_collector_role_msg(self, ctx):
        await ctx.message.delete()
        """Sends the collector message with the role button"""
        await ctx.send("Click the buttons below to join or leave your collector roles!", view=CollectorRoleButtons())

# 3. Setup function for loading the Cog
async def setup(bot):
    await bot.add_cog(RoleCog(bot))