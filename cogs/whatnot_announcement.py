import discord
from discord.ext import commands, tasks
import requests
from bs4 import BeautifulSoup

class DugOutWhatnotTracker(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.seller_url = "https://www.whatnot.com/user/thedugoutspring"
        self.is_live = False
        self.channel_id = 1496950817620492529  # Replace with your Discord Channel ID
        self.check_whatnot.start()

    def cog_unload(self):
        self.check_whatnot.cancel()

    @tasks.loop(minutes=5) # Adjust frequency as needed
    async def check_whatnot(self):
        try:
            headers = {"User-Agent": "Mozilla/5.0"}
            response = requests.get(self.seller_url, headers=headers)
            soup = BeautifulSoup(response.text, 'html.parser')

            # Look for specific "Live" indicators in the HTML
            # Note: Whatnot's classes change; inspect the page for the 'Live' badge text
            live_indicator = soup.find(string="LIVE") 

            if live_indicator and not self.is_live:
                self.is_live = True
                channel = self.bot.get_channel(self.channel_id)
                await channel.send(f"🚨 **The Dugout** is now LIVE on Whatnot! {self.seller_url}")
            elif not live_indicator:
                self.is_live = False
        except Exception as e:
            print(f"Scraping error: {e}")

class TravWhatnotTracker(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.seller_url = "https://www.whatnot.com/user/godofdespairtcg"
        self.is_live = False
        self.channel_id = 1496950817620492529  # Replace with your Discord Channel ID
        self.check_whatnot.start()

    def cog_unload(self):
        self.check_whatnot.cancel()

    @tasks.loop(minutes=5) # Adjust frequency as needed
    async def check_whatnot(self):
        try:
            headers = {"User-Agent": "Mozilla/5.0"}
            response = requests.get(self.seller_url, headers=headers)
            soup = BeautifulSoup(response.text, 'html.parser')

            # Look for specific "Live" indicators in the HTML
            # Note: Whatnot's classes change; inspect the page for the 'Live' badge text
            live_indicator = soup.find(string="LIVE") 

            if live_indicator and not self.is_live:
                self.is_live = True
                channel = self.bot.get_channel(self.channel_id)
                await channel.send(f"🚨 **God of Despair TCG** is now LIVE on Whatnot! {self.seller_url}")
            elif not live_indicator:
                self.is_live = False
        except Exception as e:
            print(f"Scraping error: {e}")

async def setup(bot):
    await bot.add_cog(DugOutWhatnotTracker(bot))
    await bot.add_cog(TravWhatnotTracker(bot))