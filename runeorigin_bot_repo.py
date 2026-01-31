import discord
from discord.ext import commands
import json
import os

# Intents für py-cord
intents = discord.Intents.default()
intents.messages = True
intents.guilds = True

bot = commands.Bot(command_prefix='!', intents=intents)

# Pfad zur Account-Datei
ACCOUNTS_FILE = 'accounts.json'

# Accounts laden oder Datei erstellen
if not os.path.exists(ACCOUNTS_FILE):
    with open(ACCOUNTS_FILE, 'w') as f:
        json.dump([], f)

# Hilfsfunktionen
def load_accounts():
    with open(ACCOUNTS_FILE, 'r') as f:
        return json.load(f)

def save_accounts(accounts):
    with open(ACCOUNTS_FILE, 'w') as f:
        json.dump(accounts, f, indent=4)

# Bot Events
@bot.event
async def on_ready():
    print(f'{bot.user} ist online!')

# Commands
@bot.command()
async def addaccount(ctx, *, account_info):
    accounts = load_accounts()
    accounts.append({'info': account_info, 'status': 'available'})
    save_accounts(accounts)
    await ctx.send(f'Account hinzugefügt: {account_info}')

@bot.command()
async def removeaccount(ctx, *, account_name):
    accounts = load_accounts()
    accounts = [a for a in accounts if account_name not in a['info']]
    save_accounts(accounts)
    await ctx.send(f'Account entfernt: {account_name}')

@bot.command()
async def sellaccount(ctx, *, account_name):
    accounts = load_accounts()
    for a in accounts:
        if account_name in a['info']:
            a['status'] = 'sold'
    save_accounts(accounts)
    await ctx.send(f'Account als verkauft markiert: {account_name}')

@bot.command()
async def listaccounts(ctx):
    accounts = load_accounts()
    if not accounts:
        await ctx.send('Keine Accounts vorhanden.')
        return
    msg = '**Aktuelle Accounts:**\n'
    for a in accounts:
        status_emoji = '🟢' if a['status'] == 'available' else '🔴'
        msg += f"{status_emoji} {a['info']}\n"
    await ctx.send(msg)

# Token aus Env-Variable
TOKEN = os.getenv('TOKEN')
bot.run(TOKEN)
