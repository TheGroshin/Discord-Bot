import discord
from discord.ext import commands

# 1. Define the Button View
class RoleButton(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None) # Set timeout to None for persistence

    @discord.ui.button(label="Get Member Role", style=discord.ButtonStyle.green, custom_id="role_button:member")
    async def assign_role(self, interaction: discord.Interaction, button: discord.ui.Button):
        role_id = 1487133233777869004 # Replace with your actual Role ID
        role = interaction.guild.get_role(role_id)

        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"Removed from {role.name}!", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"Assigned to {role.name}!", ephemeral=True)

# 2. Define the Cog
class RoleCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        # This makes the button persistent across bot restarts
        self.bot.add_view(RoleButton())

    @commands.command()
    @commands.has_permissions(manage_roles=True)
    async def send_role_msg(self, ctx):
        """Sends the message with the role button"""
        await ctx.send("Click the button below to get your role!", view=RoleButton())

# 3. Setup function for loading the Cog
async def setup(bot):
    await bot.add_cog(RoleCog(bot))