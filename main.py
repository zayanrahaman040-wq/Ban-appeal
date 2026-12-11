import discord
from discord.ext import commands
import os

TOKEN = os.getenv("DISCORD_TOKEN")
CANALE_LOG_APPEAL = 1580845685262123030

intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

# ===== SOLO IMMAGINI - NO GIF - ANIME REALISTICO =====
IMG_ANIME_1 = "https://i.imgur.com/8Km9tLL.jpg"  # Ragazza anime
IMG_ANIME_2 = "https://i.imgur.com/2vQtZBb.jpg"  # Drago anime
IMG_ANIME_3 = "https://i.imgur.com/9Zt7Q3j.jpg"  # Ragazza anime felice
IMG_ANIME_4 = "https://i.imgur.com/5Xy6Q2v.jpg"  # Ragazza anime triste
IMG_ANIME_5 = "https://i.imgur.com/7Wb8K9p.jpg"  # Anime occhi
IMG_NITRO = "https://i.imgur.com/NitroBoost.png"  # Nitro immagine
IMG_X = "https://i.imgur.com/XRed.png"  # X rossa
IMG_PIN_ROSSO = "https://i.imgur.com/PinRed.png"  # Pin rosso
IMG_DRAGON = IMG_ANIME_2
IMG_OK = IMG_ANIME_3
IMG_NO = IMG_ANIME_4

def embed_pannello():
    embed = discord.Embed(
        title="📌・BAN APPEAL - EMILIA RP 🐉",
        description=(
            "Sei stato bannato da **Emilia RP**? 📌\n\n"
            "Puoi chiedere una seconda possibilità! 💖\n\n"
            "📌 Premi **FAI APPELLO** qui sotto\n"
            "📌 Scrivi Nome Discord, Nome Roblox, Perche vuoi essere sbannato?\n"
            "📌 Premi Invia!\n\n"
            "👮 Lo staff leggerà la tua richiesta!\n"
            "⏰ Risposta in 24-48 ore!\n"
            "🐉 Emilia RP ti aspetta!\n\n"
            "⚠️ Non mentire!\n"
            "⚠️ Non spammare!\n\n"
            "Premi 📌 qui sotto! 👇"
        ),
        color=0xFF00FF
    )
    # 3 IMMAGINI DENTRO EMBED
    embed.set_author(name="📌 Emilia RP • Ban Appeal", icon_url=IMG_ANIME_1)
    embed.set_image(url=IMG_ANIME_2)
    embed.set_thumbnail(url=IMG_ANIME_3)
    embed.set_footer(text="📌 Emilia RP • Ban Appeal", icon_url=IMG_PIN_ROSSO)
    return embed

class AppealModal(discord.ui.Modal, title="📌 Ban Appeal"):
    nome_discord = discord.ui.TextInput(label="Nome Discord", placeholder="Es: wise...", required=True, max_length=50)
    nome_roblox = discord.ui.TextInput(label="Nome Roblox", placeholder="Es: wise_roblox...", required=True, max_length=50)
    perche_sban = discord.ui.TextInput(label="Perche vuoi essere sbannato?", placeholder="Perché?", style=discord.TextStyle.paragraph, required=True)

    async def on_submit(self, interaction: discord.Interaction):
        canale = bot.get_channel(CANALE_LOG_APPEAL)
        embed = discord.Embed(color=0xFFFF00)
        embed.add_field(name="Nome Discord", value=self.nome_discord.value, inline=False)
        embed.add_field(name="Nome Roblox", value=self.nome_roblox.value, inline=False)
        embed.add_field(name="Perche vuoi essere sbannato?", value=self.perche_sban.value, inline=False)
        embed.add_field(name="Utente", value=f"<@{interaction.user.id}>", inline=False)
        embed.set_author(name="📌 Nuova Richiesta", icon_url=IMG_ANIME_1)
        embed.set_image(url=IMG_DRAGON)
        embed.set_thumbnail(url=IMG_ANIME_5)
        embed.set_footer(text="📌 Emilia RP", icon_url=IMG_PIN_ROSSO)
        await canale.send(embed=embed, view=StaffView(interaction.user.id))
        await interaction.response.send_message("✅ Inviato!", ephemeral=True)

class StaffView(discord.ui.View):
    def __init__(self, user_id):
        super().__init__(timeout=None)
        self.user_id = user_id

    @discord.ui.button(label="Accetta", style=discord.ButtonStyle.green, emoji="✅")
    async def accetta(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not interaction.user.guild_permissions.ban_members:
            await interaction.response.send_message("❌ Solo staff!", ephemeral=True)
            return
        try:
            u = await bot.fetch_user(self.user_id)
            embed = discord.Embed(
                title="✅・SEI STATO ACCETTATO! - EMILIA RP 📌🐉",
                description=f"Ciao <@{self.user_id}>! 🎉\n\nIl tuo Ban Appeal è stato **ACCETTATO**! ✅\n\nSei stato **SBANNATO**! Puoi tornare in Emilia RP! 🏠\nRispetta le regole! Divertiti! Benvenuto di nuovo! 💖\n\n📌 Rileggi il regolamento\n📌 Rispetta staff e giocatori",
                color=0x00FF00
            )
            embed.set_author(name="✅ Accettato • Emilia RP", icon_url=IMG_ANIME_1)
            embed.set_image(url=IMG_OK)
            embed.set_thumbnail(url=IMG_NITRO)
            embed.set_footer(text="📌 Emilia RP • Accettato", icon_url=IMG_PIN_ROSSO)
            await u.send(embed=embed)
        except: pass
        await interaction.response.send_message("✅ Accettato!", ephemeral=True)

    @discord.ui.button(label="Rifiuta", style=discord.ButtonStyle.red, emoji="❌")
    async def rifiuta(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not interaction.user.guild_permissions.ban_members:
            await interaction.response.send_message("❌ Solo staff!", ephemeral=True)
            return
        try:
            u = await bot.fetch_user(self.user_id)
            embed = discord.Embed(
                title="❌・APPEAL RIFIUTATO - EMILIA RP 📌",
                description=f"Ciao <@{self.user_id}>... 😔\n\nIl tuo Ban Appeal è stato **RIFIUTATO**. ❌\n\nResti bannato per ora. Riprova tra 30 giorni. ⏰\nNon spammare lo staff. Pensa a cosa hai sbagliato. 🙏",
                color=0xFF0000
            )
            embed.set_author(name="❌ Rifiutato • Emilia RP", icon_url=IMG_X)
            embed.set_image(url=IMG_NO)
            embed.set_thumbnail(url=IMG_ANIME_5)
            embed.set_footer(text="📌 Emilia RP • Rifiutato", icon_url=IMG_PIN_ROSSO)
            await u.send(embed=embed)
        except: pass
        await interaction.response.send_message("❌ Rifiutato!", ephemeral=True)

class PanelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="📌 FAI APPELLO", style=discord.ButtonStyle.blurple, emoji="📌")
    async def apello(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(AppealModal())

@bot.event
async def on_ready():
    print(f"Bot online: {bot.user}")
    try:
        await bot.tree.sync()
    except Exception as e:
        print(e)

@bot.tree.command(name="pannello", description="Manda pannello Ban Appeal")
async def pannello(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("❌ Solo admin!", ephemeral=True)
        return
    await interaction.channel.send(embed=embed_pannello(), view=PanelView())
    await interaction.response.send_message("✅ Pannello mandato!", ephemeral=True)

bot.run(TOKEN)
