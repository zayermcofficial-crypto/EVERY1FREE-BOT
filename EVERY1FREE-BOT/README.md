# EVERY1FREE Discord Setup Bot

## Files
- `main.py` — Discord bot and `/setup_server` command
- `requirements.txt` — Python dependency
- `.gitignore` — prevents local secrets and cache files from being committed

## Railway deployment
1. Push this repository to GitHub.
2. Create a Railway project from the GitHub repository.
3. Add Railway Variables:
   - `DISCORD_BOT_TOKEN` = your newly generated Discord bot token
   - `DISCORD_GUILD_ID` = your Discord server (guild) ID
4. Set the Start Command to `python main.py`.
5. Deploy.

Do not commit your bot token to GitHub. If a token has been exposed, reset it in the Discord Developer Portal.

Invite the bot with the `bot` and `applications.commands` OAuth2 scopes and grant it the channel permissions it needs.
