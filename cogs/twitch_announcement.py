import discord
from discord.ext import commands, tasks
from twitchAPI.twitch import Twitch
import os

# --- Configuration ---
TWITCH_CLIENT_ID = os.getenv('TWITCH_CLIENT_ID')
TWITCH_CLIENT_SECRET = os.getenv('TWITCH_CLIENT_SECRET')
CHANNEL_ID = 1496950817620492529  # Discord Channel ID to post in
STREAMER_IDS = ["Groshin", "godofdespairatd", "NightShadesTCG"] # List of twitch IDs to watch

class StreamNotifier(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.twitch = None
        self.live_cache = set() # Stores streamers currently live
        self.check_streams.start()

    def cog_unload(self):
        self.check_streams.cancel()

    async def get_twitch_client(self):
        if self.twitch is None:
            self.twitch = await Twitch(TWITCH_CLIENT_ID, TWITCH_CLIENT_SECRET)
        return self.twitch

    @tasks.loop(minutes=2)
    async def check_streams(self):
        """Checks streams every 2 minutes and prevents double posting."""
        await self.bot.wait_until_ready()
        twitch = await self.get_twitch_client()
        channel = self.bot.get_channel(CHANNEL_ID)
        
        if not channel:
            return

        async for stream in twitch.get_streams(user_login=STREAMER_IDS):
            if stream.user_login not in self.live_cache:
                # User is live and not in cache, announce them
                self.live_cache.add(stream.user_login)
                
                embed = discord.Embed(
                    title=f"{stream.user_name} is live!",
                    description=f"{stream.title}\nPlaying: {stream.game_name}",
                    url=f"https://twitch.tv/{stream.user_login}",
                    color=0x6441a5
                )
                await channel.send(f"Hey @everyone! {stream.user_name} is now streaming!", embed=embed)
                print(f"Announced {stream.user_name}")

        # Remove streamers from cache if they went offline
        current_live_logins = []
        async for stream in twitch.get_streams(user_login=STREAMER_IDS):
            current_live_logins.append(stream.user_login)
            
        # Update cache to remove offline streamers
        self.live_cache = {user for user in self.live_cache if user in current_live_logins}

    @check_streams.before_loop
    async def before_check_streams(self):
        await self.bot.wait_until_ready()

async def setup(bot):
    await bot.add_cog(StreamNotifier(bot))