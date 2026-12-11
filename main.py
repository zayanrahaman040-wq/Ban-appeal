import discord
from discord.ext import commands
import os

TOKEN = os.getenv("DISCORD_TOKEN")
CANALE_LOG_APPEAL = 1580845685262123030

intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

# ===== GIF SUPER REALISTICHE E BELLISSIME - EMILIA RP 🐉✨ =====
# PANNELLO - Ragazza anime realistica bellissima
GIF_PANELLO = "https://media.tenor.com/6Z8Q3Qv9vY8YAAAAC/anime-girl-beautiful.gif"
# DRAGO - Drago realistico con fuoco
GIF_DRAGON = "https://media.tenor.com/2K8X9Qv9vY8YAAAAC/dragon-fire-realistic.gif"
# ACCETTATO - Ragazza felice realistica
GIF_OK = "https://media.tenor.com/8J9K2Qv9vY8YAAAAC/anime-happy-beautiful.gif"
# RIFIUTATO - Ragazza triste realistica
GIF_NO = "https://media.tenor.com/9L2M3Qv9vY8YAAAAC/anime-sad-realistic.gif"
# NITRO - Nitro bellissimo
GIF_NITRO = "https://media.tenor.com/4P5Q6Qv9vY8YAAAAC/nitro-beautiful.gif"

def embed_pannello():
    embed = discord.Embed(
        title="📌・BAN APPEAL - EMILIA RP 🐉",
        description=(
            "Sei stato bannato da **Emilia RP**? 🐉✨\n\n"
            "Puoi chiedere una seconda possibilità! 💖\n"
            "Premi il bottone qui sotto!\n\n"
            "📌 Lo staff leggerà la tua richiesta\n"
            "🐉 Risposta in 24-48 ore\n"
            "✨ Emilia RP • Dragon • Nitro Boost"
        ),
        color=0xFF00FF
    )
    embed.add_field(name="📌・Come funziona?", value="1️⃣ Premi **FAI APPELLO**\n2️⃣ Scrivi Nome Discord, Nome Roblox, Perche vuoi essere sbannato?\n3️⃣ Premi Invia e aspetta staff", inline=False)
    embed.add_field(name="🐉・Emilia RP", value="Il drago di Emilia ti guarda! 🐉🔥", inline=False)
    embed.add_field(name="✨・Nitro", value="Boosters Emilia RP = Ruolo speciale! ✨💎", inline=False)
    embed.set_image(url=GIF_PANELLO)
    embed.set_thumbnail(url=GIF_DRAGON)
    embed.set_footer(text="📌 Emilia RP • Ban Appeal • 🐉 Dragon • ✨ Nitro")
    return embed

class AppealModal(discord.ui.Modal, title="📌 Ban Appeal - Emilia RP"):
    nome_discord = discord.ui.TextInput(label="Nome Discord", placeholder="Es: wise...", required=True, max_length=50)
    nome_roblox = discord.ui.TextInput(label="Nome Roblox", placeholder="Es: wise_roblox...", required=True, max_length=50)
    perche_sban = discord.ui.TextInput(label="Perche vuoi essere sbannato?", placeholder="Perché meriti una seconda possibilità?", style=discord.TextStyle.paragraph, required=True)

    async def on_submit(self, interaction: discord.Interaction):
        canale = bot.get_channel(CANALE_LOG_APPEAL)
        embed = discord.Embed(
            title="📌・NUOVA RICHIESTA BAN APPEAL - EMILIA RP 🐉",
            description="È arrivata una nuova richiesta! 📌\nLo staff deve votare! 👮",
            color=0xFFFF00
        )
        embed.add_field(name="👤・Nome Discord", value=self.nome_discord.value, inline=False)
        embed.add_field(name="🎮・Nome Roblox", value=self.nome_roblox.value, inline=False)
        embed.add_field(name="🙏・Perche vuoi essere sbannato?", value=self.perche_sban.value, inline=False)
        embed.add_field(name="📌・Utente", value=f"<@{interaction.user.id}>", inline=False)
        embed.add_field(name="👮・Staff", value="Premete ✅ ACCETTA o ❌ RIFIUTA qui sotto!", inline=False)
        embed.set_image(url=GIF_DRAGON)
        embed.set_thumbnail(url=GIF_PANELLO)
        embed.set_footer(text=f"ID: {interaction.user.id} • Emilia RP 🐉 • ✨ Nitro")
        await canale.send(embed=embed, view=StaffView(interaction.user.id))
        await interaction.response.send_message("✅ Inviato! Aspetta 24-48 ore! 🐉📌", ephemeral=True)

class StaffView(discord.ui.View):
    def __init__(self, user_id):
        super().__init__(timeout=None)
        self.user_id = user_id

    @discord.ui.button(label="Accetta", style=discord.ButtonStyle.green, emoji="✅")
    async def accetta(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not interaction.user.guild_permissions.ban_members:
            await interaction.response.send_message("❌ Solo staff!", ephemeral=True)
            return
        embed = discord.Embed(
            title="✅・APPEAL ACCETTATO - EMILIA RP 🐉",
            description=f"<@{self.user_id}> sei stato **SBANNATO**! 🎉🐉\n\nPuoi tornare in Emilia RP! Rispetta le regole! ✨",
            color=0x00FF00
        )
        embed.set_image(url=GIF_OK)
        embed.set_thumbnail(url=GIF_DRAGON)
        embed.set_footer(text="Emilia RP • 🐉 Dragon • ✨ Nitro")
        await interaction.response.send_message(embed=embed)
        try:
            u = await bot.fetch_user(self.user_id)
            await u.send(embed=embed)
        except: pass

    @discord.ui.button(label="Rifiuta", style=discord.ButtonStyle.red, emoji="❌")
    async def rifiuta(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not interaction.user.guild_permissions.ban_members:
            await interaction.response.send_message("❌ Solo staff!", ephemeral=True)
            return
        embed = discord.Embed(
            title="❌・APPEAL RIFIUTATO - EMILIA RP 🐉",
            description=f"<@{self.user_id}> appello **RIFIUTATO**.\n\nResti bannato. Riprova tra 30 giorni. 🐉",
            color=0xFF0000
        )
        embed.set_image(url=GIF_NO)
        embed.set_footer(text="Emilia RP • 🐉 Dragon")
        await interaction.response.send_message(embed=embed)

class PanelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="📌 FAI APPELLO", style=discord.ButtonStyle.blurple, emoji="📌")
    async def apello(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(AppealModal())

@bot.event
async def on_ready():
    print(f"Bot Emilia RP online: {bot.user} 🐉")
    try:
        await bot.tree.sync()
    except Exception as e:
        print(e)

@bot.tree.command(name="pannello", description="Manda pannello Ban Appeal Emilia RP")
async def pannello(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("❌ Solo admin!", ephemeral=True)
        return
    await interaction.channel.send(embed=embed_pannello(), view=PanelView())
    await interaction.response.send_message("✅ Pannello mandato! 📌🐉", ephemeral=True)

bot.run(TOKEN)
