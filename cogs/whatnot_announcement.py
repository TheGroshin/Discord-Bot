import discord
from discord.ext import commands, tasks
import aiohttp # Install with: pip install aiohttp

class WhatnotAnnouncer(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.whatnot_url = ["https://www.whatnot.com/user/thedugoutspring", "https://www.whatnot.com/user/godofdespairtcg"]
        self.channel_id = 1496950817620492529  # Replace with your channel ID
        self.is_live = False
        self.check_whatnot.start()  # Start the background task

    def cog_unload(self):
        self.check_whatnot.cancel()  # Stop task if cog is unloaded

    @tasks.loop(minutes=5)  # Check every 5 minutes
    async def check_whatnot(self):
        # 1. Fetch the webpage content to see if it's live
        async with aiohttp.ClientSession() as session:
            async with session.get(self.whatnot_url) as r:
                if r.status == 200:
                    text = await r.text()
                    # 2. Add logic to check if 'live' is in the text
                    # This depends on how Whatnot structures their HTML
                    if "isLive" in text or "live" in text.lower():
                        if not self.is_live:
                            channel = self.bot.get_channel(self.channel_id)
                            if channel:
                                await channel.send(f"🔴 **Whatnot Show is LIVE!** 🔴\n{self.whatnot_url}")
                            self.is_live = True
                    else:
                        self.is_live = False

    @check_whatnot.before_loop
    async def before_check(self):
        await self.bot.wait_until_ready()

def setup(bot):
    bot.add_cog(WhatnotAnnouncer(bot))

