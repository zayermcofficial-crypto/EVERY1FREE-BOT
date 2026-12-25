import os
import discord
from discord.ext import commands
from discord import app_commands

TOKEN = os.getenv("MTU4NTkxMDE4NDgzNDg5NTk4NQ.GWOqit.94P-8eAXi-KMJz3v2q1FoxXPDi9c9hcpRMfDd8")
GUILD_ID = int(os.getenv("1585906914905165930", "0"))

if not TOKEN or not GUILD_ID:
    raise RuntimeError("Missing DISCORD_BOT_TOKEN or DISCORD_GUILD_ID")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)
guild_ref = discord.Object(id=GUILD_ID)

LAYOUT = {
    "╭━━━・୨ 𝐈𝐍𝐅𝐎𝐑𝐌𝐀𝐓𝐈𝐎𝐍 ୧・━━━╮": [
        ("・📌・𝓌𝑒𝓁𝒸𝑜𝓂𝑒", "text"),
        ("・📢・𝒶𝓃𝓃𝑜𝓊𝓃𝒸𝑒𝓂𝑒𝓃𝓉𝓈", "text"),
        ("・📜・𝓇𝓊𝓁𝑒𝓈", "text"),
        ("・🌐・𝓈𝑒𝓇𝓋𝑒𝓇-𝒾𝓃𝒻𝑜", "text"),
        ("・🎭・𝓈𝑒𝓁𝑒𝒸𝓉-𝓇𝑜𝓁𝑒𝓈", "text"),
        ("・📡・𝓈𝑒𝓇𝓋𝑒𝑟-𝓈𝑡𝑎𝑡𝑢𝑠", "text"),
    ],
    "╭━━━・୨ 𝓒𝓞𝓜𝓜𝓤𝓝𝓘𝓣𝓨 ୧・━━━╮": [
        ("・💬・𝒸𝒽𝒶𝓉-𝓁𝑜𝓊𝓃𝑔𝑒", "text"),
        ("・👋・𝒾𝓃𝓉𝓇𝑜𝒹𝓊𝒸𝓉𝒾𝑜𝓃𝓈", "text"),
        ("・📸・𝓂𝑒𝒹𝒾𝒶-𝓏𝑜𝓃𝑒", "text"),
        ("・🤖・𝒷𝑜𝓉-𝒸𝑜𝓂𝓂𝒶𝓃𝒹𝓈", "text"),
        ("・💡・𝒾𝒹𝑒𝒶𝓈-𝒶𝓃𝒹-𝓈𝓊𝑔𝑔𝑒𝓈𝓉𝒾𝑜𝓃𝓈", "text"),
        ("・🎉・𝑔𝒾𝓋𝑒𝒶𝓌𝒶𝓎𝓈", "text"),
    ],
    "╭━━━・୨ 𝐇𝐎𝐒𝐓𝐈𝐍𝐆 𝐇𝐔𝐁 ୧・━━━╮": [
        ("・☁️・𝖍𝖔𝖘𝖙𝖎𝖓𝖌-𝖎𝖓𝖋𝖔", "text"),
        ("・⛏️・𝖒𝖎𝖓𝖊𝖈𝖗𝖆𝖋𝖙-𝖍𝖔𝖘𝖙𝖎𝖓𝖌", "text"),
        ("・🖥️・𝖛𝖕𝖘-𝖍𝖔𝖘𝖙𝖎𝖓𝖌", "text"),
        ("・🌍・𝖜𝖊𝖇-𝖍𝖔𝖘𝖙𝖎𝖓𝖌", "text"),
        ("・🚀・𝖓𝖊𝖜-𝖘𝖊𝖗𝖛𝖎𝖈𝖊𝖘", "text"),
        ("・📊・𝖓𝖊𝖙𝖜𝖔𝖗𝖐-𝖘𝖙𝖆𝖙𝖚𝖘", "text"),
    ],
    "╭━━━・୨ 𝓢𝓤𝓟𝓟𝓞𝓡𝓣 ୧・━━━╮": [
        ("・🎫・𝓬𝓻𝓮𝓪𝓽𝓮-𝓽𝓲𝓬𝓴𝓮𝓽", "text"),
        ("・🛠️・𝓽𝓮𝓬𝓱𝓷𝓲𝓬𝓪𝓵-𝓱𝓮𝓵𝓹", "text"),
        ("・🐛・𝓫𝓾𝓰-𝓻𝓮𝓹𝓸𝓻𝓽𝓼", "text"),
        ("・❔・𝓯𝓪𝓺", "text"),
        ("・📨・𝓬𝓸𝓷𝓽𝓪𝓬𝓽-𝓼𝓾𝓹𝓹𝓸𝓻𝓽", "text"),
    ],
    "╭━━━・୨ 𝐃𝐄𝐕𝐄𝐋𝐎𝐏𝐄𝐑 𝐙𝐎𝐍𝐄 ୧・━━━╮": [
        ("・💻・𝙙𝙚𝙫-𝙘𝙝𝙖𝙩", "text"),
        ("・⚙️・𝙥𝙧𝙤𝙟𝙚𝙘𝙩𝙨", "text"),
        ("・📦・𝙧𝙚𝙨𝙤𝙪𝙧𝙘𝙚𝙨", "text"),
        ("・🧪・𝙨𝙝𝙤𝙬𝙘𝙖𝙨𝙚", "text"),
    ],
    "╭━━━・୨ 𝐕𝐎𝐈𝐂𝐄 𝐋𝐎𝐔𝐍𝐆𝐄 ୧・━━━╮": [
        ("・🔊・𝘾𝙝𝙞𝙡𝙡 𝙍𝙤𝙤𝙢", "voice"),
        ("・🎮・𝙂𝙖𝙢𝙞𝙣𝙜 𝙍𝙤𝙤𝙢", "voice"),
        ("・💻・𝘿𝙚𝙫 𝙍𝙤𝙤𝙢", "voice"),
        ("・🌙・𝘼𝙁𝙆", "voice"),
    ],
    "╭━━━・୨ 𝐒𝐓𝐀𝐅𝐅 𝐇𝐐 ୧・━━━╮": [
        ("・👑・𝕤𝕥𝕒𝕗𝕗-𝕔𝕙𝕒𝕥", "text"),
        ("・📋・𝕤𝕥𝕒𝕗𝕗-𝕟𝕠𝕥𝕚𝕔𝕖𝕤", "text"),
        ("・🛡️・𝕞𝕠𝕕-𝕝𝕠𝕘𝕤", "text"),
        ("・📂・𝕣𝕖𝕡𝕠𝕣𝕥𝕤", "text"),
    ],
}


@bot.event
async def on_ready():
    if not getattr(bot, "commands_synced", False):
        await bot.tree.sync(guild=guild_ref)
        bot.commands_synced = True

    print(f"Logged in as {bot.user}")
    print("EVERY1FREE setup system online.")


@bot.tree.command(
    name="setup_server",
    description="Create the complete EVERY1FREE server layout.",
    guild=guild_ref,
)
@app_commands.checks.has_permissions(administrator=True)
async def setup_server(interaction: discord.Interaction):
    await interaction.response.send_message(
        "⏳ Setting up EVERY1FREE...", ephemeral=True
    )

    guild = interaction.guild
    if guild is None:
        await interaction.followup.send(
            "❌ Use this command inside a server.", ephemeral=True
        )
        return

    categories_created = 0
    channels_created = 0
    skipped = 0

    try:
        for category_name, channels in LAYOUT.items():
            is_staff = "𝐒𝐓𝐀𝐅𝐅 𝐇𝐐" in category_name

            category = discord.utils.get(
                guild.categories, name=category_name
            )

            if category is None:
                category = await guild.create_category(category_name)
                categories_created += 1

            if is_staff:
                overwrites = dict(category.overwrites)
                overwrites[guild.default_role] = discord.PermissionOverwrite(
                    view_channel=False
                )
                overwrites[guild.me] = discord.PermissionOverwrite(
                    view_channel=True,
                    manage_channels=True,
                )
                await category.edit(overwrites=overwrites)

            for channel_name, channel_type in channels:
                if channel_type == "text":
                    existing = discord.utils.get(
                        category.text_channels, name=channel_name
                    )
                    if existing is None:
                        await guild.create_text_channel(
                            channel_name,
                            category=category,
                            sync_permissions=is_staff,
                        )
                        channels_created += 1
                    else:
                        skipped += 1
                        if is_staff:
                            await existing.edit(sync_permissions=True)

                elif channel_type == "voice":
                    existing = discord.utils.get(
                        category.voice_channels, name=channel_name
                    )
                    if existing is None:
                        await guild.create_voice_channel(
                            channel_name, category=category
                        )
                        channels_created += 1
                    else:
                        skipped += 1

        await interaction.followup.send(
            "✅ **EVERY1FREE SETUP COMPLETE**\n\n"
            f"Categories created: `{categories_created}`\n"
            f"Channels created: `{channels_created}`\n"
            f"Existing channels skipped: `{skipped}`\n\n"
            "Your server layout is ready!",
            ephemeral=True,
        )

    except discord.Forbidden:
        await interaction.followup.send(
            "❌ Missing Discord permissions. Give the bot Manage Channels "
            "and View Channels.",
            ephemeral=True,
        )
    except discord.HTTPException as error:
        await interaction.followup.send(
            f"❌ Discord API error: `{error}`", ephemeral=True
        )


@setup_server.error
async def setup_server_error(
    interaction: discord.Interaction,
    error: app_commands.AppCommandError,
):
    if isinstance(error, app_commands.MissingPermissions):
        message = "❌ You need Administrator permission."
    else:
        message = f"❌ Command error: `{error}`"

    if interaction.response.is_done():
        await interaction.followup.send(message, ephemeral=True)
    else:
        await interaction.response.send_message(message, ephemeral=True)


bot.run(TOKEN)
