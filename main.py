import discord
from discord.ext import commands
import os

TOKEN = os.getenv("DISCORD_TOKEN")
CANALE_LOG_APPEAL = 1580845685262123030

intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

# ===== 10 GIF - SOLO ANIME REALISTICO - NO GATTO NO BIMBO =====
GIF_ANIME_1 = "https://media.giphy.com/media/3o7aD2saalBwwftBIY/giphy.gif"  # Ragazza anime realistica
GIF_ANIME_2 = "https://media.giphy.com/media/l0HlBO7eyXzSZkJri/giphy.gif"  # Drago anime
GIF_ANIME_3 = "https://media.giphy.com/media/26tknCqiJrBQGbxqY/giphy.gif"  # Anime felice
GIF_ANIME_4 = "https://media.giphy.com/media/9Y5BbDSkSTiY8/giphy.gif"  # Anime triste
GIF_ANIME_5 = "https://media.giphy.com/media/3o7aD2saalBwwftBIY/giphy.gif"  # Anime occhi
GIF_NITRO = "https://media.giphy.com/media/3o7aD2saalBwwftBIY/giphy.gif"  # Nitro GIF
GIF_X = "https://media.giphy.com/media/9Y5BbDSkSTiY8/giphy.gif"  # X GIF
GIF_PIN_ROSSO = "https://media.giphy.com/media/l0HlBO7eyXzSZkJri/giphy.gif"  # Rosso che gira come PIN 📌
GIF_DRAGON = GIF_ANIME_2
GIF_OK = GIF_ANIME_3
GIF_NO = GIF_ANIME_4

# ===== PANNELLO - 3 GIF DENTRO EMBED! =====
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
    # 3 GIF DENTRO EMBED - NON FUORI!
    embed.set_author(name="📌 Emilia RP • Ban Appeal", icon_url=GIF_ANIME_1)  # GIF 1 - SOPRA
    embed.set_image(url=GIF_ANIME_2)  # GIF 2 - GRANDE IN MEZZO
    embed.set_thumbnail(url=GIF_ANIME_3)  # GIF 3 - PICCOLA A DESTRA
    embed.set_footer(text="📌 Emilia RP • Ban Appeal", icon_url=GIF_PIN_ROSSO)  # GIF PIN ROSSO CHE GIRA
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
        # 3 GIF DENTRO EMBED RICHIESTA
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
            # DM ACCETTA - 3 GIF DENTRO + NITRO GIF
            embed = discord.Embed(
                title="✅・SEI STATO ACCETTATO! - EMILIA RP 📌🐉",
                description=(
                    f"Ciao <@{self.user_id}>! 🎉\n\n"
                    "Il tuo Ban Appeal è stato **ACCETTATO**! ✅\n\n"
                    "Sei stato **SBANNATO**! Puoi tornare in Emilia RP! 🏠\n"
                    "Rispetta le regole! Divertiti! Benvenuto di nuovo! 💖\n\n"
                    "📌 Rileggi il regolamento\n"
                    "📌 Rispetta staff e giocatori\n"
                    "✨ Grazie per essere tornato!"
                ),
                color=0x00FF00
            )
            embed.set_author(name="✅ Accettato • Emilia RP", icon_url=GIF_ANIME_1)  # GIF 1
            embed.set_image(url=GIF_OK)  # GIF 2
            embed.set_thumbnail(url=GIF_NITRO)  # GIF 3 - NITRO GIF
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
            # DM RIFIUTA - 3 GIF DENTRO + X GIF + PIN ROSSO CHE GIRA
            embed = discord.Embed(
                title="❌・APPEAL RIFIUTATO - EMILIA RP 📌",
                description=(
                    f"Ciao <@{self.user_id}>... 😔\n\n"
                    "Il tuo Ban Appeal è stato **RIFIUTATO**. ❌\n\n"
                    "Resti bannato per ora. Riprova tra 30 giorni. ⏰\n"
                    "Non spammare lo staff. Pensa a cosa hai sbagliato. 🙏\n\n"
                    "📌 Se vuoi tornare, dimostra di essere cambiato!"
                ),
                color=0xFF0000
            )
            embed.set_author(name="❌ Rifiutato • Emilia RP", icon_url=GIF_X)  # GIF X
            embed.set_image(url=GIF_NO)  # GIF 2
            embed.set_thumbnail(url=GIF_ANIME_5)  # GIF 3
            embed.set_footer(text="📌 Emilia RP • Rifiutato", icon_url=GIF_PIN_ROSSO)  # PIN ROSSO CHE GIRA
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
