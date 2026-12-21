import os

import discord
from discord import app_commands
from dotenv import load_dotenv


class Happy(discord.Client):
    def __init__(self) -> None:
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)
        self.tree.add_command(ping)

    async def on_ready(self):
        if self.user is not None:
            print(f"Logged in as {self.user} (ID: {self.user.id})")
        else:
            print("Logged in as Unknown User (ID: Unknown)")
        print("Connected to Discord servers.")

    async def setup_hook(self) -> None:
        synced = await self.tree.sync()
        print(f"Attempted to sync {len(synced)} commands globally.")


@app_commands.command(description="Check the bot's Discord gateway latency.")
async def ping(interaction: discord.Interaction) -> None:
    latency_ms = interaction.client.latency * 1000
    await interaction.response.send_message(f"Pong! {latency_ms:.0f} ms")

def main() -> None:
    load_dotenv(".env")
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise SystemExit("Set DISCORD_TOKEN before starting the bot.")
    Happy().run(token)
