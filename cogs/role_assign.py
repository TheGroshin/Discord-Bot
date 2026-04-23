import discord
from discord.ext import commands

# 1. Define the Button View
class RoleButton(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None) # Set timeout to None for persistence

    @discord.ui.button(label="Get Member Roles", style=discord.ButtonStyle.green, custom_id="role_button")
    async def assign_roles(self, interaction: discord.Interaction, button: discord.ui.Button):
        role_ids = 1487133233777869004 # Replace with your actual Role ID
        roles = [interaction.guild.get_role(rid) for rid in role_ids if interaction.guild.get_role(rid)]

        if roles:
            # Assigning multiple roles at once
            await interaction.user.add_roles(*roles) 
            await interaction.response.send_message(f"Assigned {len(roles)} roles!", ephemeral=True)
        else:
            await interaction.response.send_message("Roles not found.", ephemeral=True)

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
        await ctx.send("Click the buttons below to get your roles!", view=RoleButton())

# 3. Setup function for loading the Cog
async def setup(bot):
    await bot.add_cog(RoleCog(bot))