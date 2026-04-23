import discord
from discord.ext import commands

class StreamNotifier(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        # List of Discord User IDs to track
        self.target_user_ids = [123118024877146113, 470728068168941590]
        # ID of the channel where announcements should be sent
        self.announcement_channel_id = 1496950817620492529

    @commands.Cog.listener()
    async def on_presence_update(self, before, after):
        # 1. Filter for the specific users we care about
        if after.id not in self.target_user_ids:
            return

        # 2. Check if they just started streaming
        # before.activity is what they were doing; after.activity is current
        is_streaming_now = any(isinstance(a, discord.Streaming) for a in after.activities)
        was_streaming_before = any(isinstance(a, discord.Streaming) for a in before.activities)

        if is_streaming_now and not was_streaming_before:
            # Find the streaming activity to get the URL and title
            stream_activity = next(a for a in after.activities if isinstance(a, discord.Streaming))
            
            channel = self.bot.get_channel(self.announcement_channel_id)
            if channel:
                message = f"🔴 **{after.display_name}** is now live!\n**Title:** {stream_activity.name}\n**Link:** {stream_activity.url}"
                await channel.send(message)

async def setup(bot):
    await bot.add_cog(StreamNotifier(bot))
