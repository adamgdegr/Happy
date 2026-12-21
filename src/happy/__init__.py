import os

import discord
from dotenv import load_dotenv


class Happy(discord.Bot):
    def __init__(self) -> None:
        super().__init__(intents=discord.Intents.default())
        self.add_application_command(ping)

    async def on_ready(self):
        if self.user is not None:
            print(f"Logged in as {self.user} (ID: {self.user.id})")
        else:
            print("Logged in as Unknown User (ID: Unknown)")
        print("Connected to Discord servers.")


@discord.slash_command(description="Check the bot's Discord gateway latency.")
async def ping(ctx: discord.ApplicationContext) -> None:
    latency_ms = ctx.bot.latency * 1000
    await ctx.respond(f"Pong! {latency_ms:.0f} ms")


def main() -> None:
    load_dotenv(".env")
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise SystemExit("Set DISCORD_TOKEN before starting the bot.")
    Happy().run(token)
