import os
import discord
from discord import app_commands

class UserLinkBot(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

bot = UserLinkBot()

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} - Online 24/7!")

@bot.tree.context_menu(name="Get CDN Link")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def get_cdn_link(interaction: discord.Interaction, message: discord.Message):
    urls = [att.url for att in message.attachments]
    for embed in message.embeds:
        if embed.video and embed.video.url:
            urls.append(embed.video.url)
        elif embed.image and embed.image.url:
            urls.append(embed.image.url)

    if not urls:
        await interaction.response.send_message("No attachments or embedded media found.", ephemeral=True)
        return

    formatted = "\n".join(f"<{u}>" for u in urls)
    await interaction.response.send_message(formatted, ephemeral=True)

bot.run(os.environ["DISCORD_TOKEN"])
