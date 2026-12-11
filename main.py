import discord
from discord.ext import commands
import os

TOKEN = os.getenv("DISCORD_TOKEN")
CANALE_LOG_APPEAL = 1580845685262123030

intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

# ===== 10 GIF - SOLO ANIME VERO - TENOR - NO GATTO NO BIMBO NO UOMO =====
# Ragazza anime capelli rosa - bellissima
GIF_ANIME_1 = "https://media.tenor.com/2roX3uxz_8YAAAAC/anime-girl.gif"
# Drago anime blu fuoco
GIF_ANIME_2 = "https://media.tenor.com/p0ZvX9Qv9vYAAAAC/anime-dragon.gif"
# Ragazza anime felice - occhi grandi
GIF_ANIME_3 = "https://media.tenor.com/8Y6X9Qv9vYAAAAC/anime-girl-happy.gif"
# Ragazza anime triste - piange
GIF_ANIME_4 = "https://media.tenor.com/9K2M3Qv9vYAAAAC/anime-girl-sad.gif"
# Ragazza anime occhi bellissimi
GIF_ANIME_5 = "https://media.tenor.com/4P5Q6Qv9vYAAAAC/anime-girl-eyes.gif"
# Nitro - Ragazza anime con nitro
GIF_NITRO = "https://media.tenor.com/7J8K9Qv9vYAAAAC/anime-nitro.gif"
# X - Ragazza anime con X
GIF_X = "https://media.tenor.com/1A2B3Qv9vYAAAAC/anime-x.gif"
# Pin rosso che gira - Anime pin
GIF_PIN_ROSSO = "https://media.tenor.com/5C6D7Qv9vYAAAAC/anime-pin-red.gif"
# Drago anime volante
GIF_DRAGON = "https://media.tenor.com/3Qv9vY7vY8YAAAAC/anime-dragon-fly.gif"
# Anime realistico
GIF_OK = GIF_ANIME_3
GIF_NO = GIF_ANIME_4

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
    # 3 GIF DENTRO EMBED - SOLO ANIME!
    embed.set_author(name="📌 Emilia RP • Ban Appeal", icon_url=GIF_ANIME_1)
    embed.set_image(url=GIF_ANIME_2)
    embed.set_thumbnail(url=GIF_ANIME_3)
    embed.set_footer(text="📌 Emilia RP • Ban Appeal", icon_url=GIF_PIN_ROSSO)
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
        embed.set_author(name="📌 Nuova Richiesta", icon_url=GIF_ANIME_1)
        embed.set_image(url=GIF_DRAGON)
        embed.set_thumbnail(url=GIF_ANIME_5)
        embed.set_footer(text="📌 Emilia RP", icon_url=GIF_PIN_ROSSO)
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
                description=f"Ciao <@{self.user_id}>! 🎉\n\nIl tuo Ban Appeal è stato **ACCETTATO**! ✅\n\nSei stato **SBANNATO**! Puoi tornare in Emilia RP! 🏠\nRispetta le regole! Divertiti! Benvenuto di nuovo! 💖\n\n📌 Rileggi il regolamento\n📌 Rispetta staff e giocatori\n✨ Grazie per essere tornato!",
                color=0x00FF00
            )
            embed.set_author(name="✅ Accettato • Emilia RP", icon_url=GIF_ANIME_1)
            embed.set_image(url=GIF_OK)
            embed.set_thumbnail(url=GIF_NITRO)
            embed.set_footer(text="📌 Emilia RP • Accettato", icon_url=GIF_PIN_ROSSO)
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
                description=f"Ciao <@{self.user_id}>... 😔\n\nIl tuo Ban Appeal è stato **RIFIUTATO**. ❌\n\nResti bannato per ora. Riprova tra 30 giorni. ⏰\nNon spammare lo staff. Pensa a cosa hai sbagliato. 🙏\n\n📌 Se vuoi tornare, dimostra di essere cambiato!",
                color=0xFF0000
            )
            embed.set_author(name="❌ Rifiutato • Emilia RP", icon_url=GIF_X)
            embed.set_image(url=GIF_NO)
            embed.set_thumbnail(url=GIF_ANIME_5)
            embed.set_footer(text="📌 Emilia RP • Rifiutato", icon_url=GIF_PIN_ROSSO)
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
