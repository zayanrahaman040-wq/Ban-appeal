import discord
from discord.ext import commands
import os

TOKEN = os.getenv("DISCORD_TOKEN")
CANALE_LOG_APPEAL = 1580845685262123030

intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

# ===== LE TUE GIF VERE - SEMPRE DENTRO EMBED! =====
GIF_PANNELLO = "https://cdn.discordapp.com/attachments/1580845588814233680/1580865943184216114/image0.gif?ex=6b1d07a3&is=6b1bb623&hm=965638699f5283b794e4f5da0ffd716da91fcb7a6ff14168af61627ec4cfedcd&"
GIF_ACCETTA = "https://cdn.discordapp.com/attachments/1580845588814233680/1580865943914029157/image2.gif?ex=6b1d07a4&is=6b1bb624&hm=a4647be8a2d8996f7b4cfd594e1024dc755350b9b651b2e7abe875fe665d0f5c&"
GIF_RIFIUTA = "https://cdn.discordapp.com/attachments/1580845588814233680/1580865943540600832/image1.gif?ex=6b1d07a4&is=6b1bb624&hm=20023d79ee64b098ec920df11fe754d780e7da574e9754b3eda942296f661167&"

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
            "⏰ Risposta in 24-48 ore!\n\n"
            "Premi 📌 qui sotto! 👇"
        ),
        color=0xFF00FF
    )
    # GIF DENTRO EMBED
    embed.set_author(name="📌 Emilia RP • Ban Appeal", icon_url=GIF_PANNELLO)
    embed.set_image(url=GIF_PANNELLO)
    embed.set_thumbnail(url=GIF_PANNELLO)
    embed.set_footer(text="📌 Emilia RP", icon_url=GIF_PANNELLO)
    return embed

class AppealModal(discord.ui.Modal, title="📌 Ban Appeal"):
    nome_discord = discord.ui.TextInput(label="Nome Discord", placeholder="Es: wise...", required=True, max_length=50)
    nome_roblox = discord.ui.TextInput(label="Nome Roblox", placeholder="Es: wise_roblox...", required=True, max_length=50)
    perche_sban = discord.ui.TextInput(label="Perche vuoi essere sbannato?", placeholder="Perché?", style=discord.TextStyle.paragraph, required=True)

    async def on_submit(self, interaction: discord.Interaction):
        canale = bot.get_channel(CANALE_LOG_APPEAL)
        embed = discord.Embed(title="📌・NUOVA RICHIESTA", color=0xFFFF00)
        embed.add_field(name="Nome Discord", value=self.nome_discord.value, inline=False)
        embed.add_field(name="Nome Roblox", value=self.nome_roblox.value, inline=False)
        embed.add_field(name="Perche vuoi essere sbannato?", value=self.perche_sban.value, inline=False)
        embed.add_field(name="Utente", value=f"<@{interaction.user.id}>", inline=False)
        embed.add_field(name="Stato", value="⏳ In attesa...", inline=False)
        embed.set_author(name="📌 Nuova Richiesta", icon_url=GIF_PANNELLO)
        embed.set_image(url=GIF_PANNELLO)
        embed.set_thumbnail(url=GIF_PANNELLO)
        embed.set_footer(text="📌 Emilia RP", icon_url=GIF_PANNELLO)
        await canale.send(embed=embed, view=StaffView(interaction.user.id, self.nome_discord.value, self.nome_roblox.value, self.perche_sban.value))
        await interaction.response.send_message("✅ Inviato!", ephemeral=True)

class StaffView(discord.ui.View):
    def __init__(self, user_id, nome_discord, nome_roblox, perche):
        super().__init__(timeout=None)
        self.user_id = user_id
        self.nome_discord = nome_discord
        self.nome_roblox = nome_roblox
        self.perche = perche

    @discord.ui.button(label="Accetta", style=discord.ButtonStyle.green, emoji="✅")
    async def accetta(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not interaction.user.guild_permissions.ban_members:
            await interaction.response.send_message("❌ Solo staff!", ephemeral=True)
            return
        # 1. TOGLI I BOTTONI - SPARISCONO!
        embed_done = discord.Embed(title="✅・ACCETTATO - EMILIA RP 📌", color=0x00FF00)
        embed_done.add_field(name="Nome Discord", value=self.nome_discord, inline=False)
        embed_done.add_field(name="Nome Roblox", value=self.nome_roblox, inline=False)
        embed_done.add_field(name="Perche vuoi essere sbannato?", value=self.perche, inline=False)
        embed_done.add_field(name="Utente", value=f"<@{self.user_id}>", inline=False)
        embed_done.add_field(name="Stato", value=f"✅ Accettato da {interaction.user.mention}", inline=False)
        # GIF DENTRO EMBED
        embed_done.set_author(name="✅ Accettato", icon_url=GIF_ACCETTA)
        embed_done.set_image(url=GIF_ACCETTA)
        embed_done.set_thumbnail(url=GIF_ACCETTA)
        embed_done.set_footer(text="📌 Emilia RP • Accettato", icon_url=GIF_ACCETTA)
        await interaction.message.edit(embed=embed_done, view=None)  # BOTTONI SPARISCONO!

        # 2. DM - GIF DENTRO EMBED
        try:
            u = await bot.fetch_user(self.user_id)
            embed_dm = discord.Embed(
                title="✅・SEI STATO ACCETTATO! - EMILIA RP 📌🐉",
                description=f"Ciao <@{self.user_id}>! 🎉\n\nIl tuo Ban Appeal è stato **ACCETTATO**! ✅\n\nSei stato **SBANNATO**! Puoi tornare in Emilia RP! 🏠\nRispetta le regole! Divertiti! Benvenuto di nuovo! 💖",
                color=0x00FF00
            )
            embed_dm.set_author(name="✅ Accettato", icon_url=GIF_ACCETTA)
            embed_dm.set_image(url=GIF_ACCETTA)
            embed_dm.set_thumbnail(url=GIF_ACCETTA)
            embed_dm.set_footer(text="📌 Emilia RP", icon_url=GIF_ACCETTA)
            await u.send(embed=embed_dm)
        except: pass
        await interaction.response.send_message("✅ Accettato! Bottoni tolti!", ephemeral=True)

    @discord.ui.button(label="Rifiuta", style=discord.ButtonStyle.red, emoji="❌")
    async def rifiuta(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not interaction.user.guild_permissions.ban_members:
            await interaction.response.send_message("❌ Solo staff!", ephemeral=True)
            return
        # 1. TOGLI I BOTTONI - SPARISCONO!
        embed_done = discord.Embed(title="❌・RIFIUTATO - EMILIA RP 📌", color=0xFF0000)
        embed_done.add_field(name="Nome Discord", value=self.nome_discord, inline=False)
        embed_done.add_field(name="Nome Roblox", value=self.nome_roblox, inline=False)
        embed_done.add_field(name="Perche vuoi essere sbannato?", value=self.perche, inline=False)
        embed_done.add_field(name="Utente", value=f"<@{self.user_id}>", inline=False)
        embed_done.add_field(name="Stato", value=f"❌ Rifiutato da {interaction.user.mention}", inline=False)
        # GIF DENTRO EMBED
        embed_done.set_author(name="❌ Rifiutato", icon_url=GIF_RIFIUTA)
        embed_done.set_image(url=GIF_RIFIUTA)
        embed_done.set_thumbnail(url=GIF_RIFIUTA)
        embed_done.set_footer(text="📌 Emilia RP • Rifiutato", icon_url=GIF_RIFIUTA)
        await interaction.message.edit(embed=embed_done, view=None)  # BOTTONI SPARISCONO!

        # 2. DM - GIF DENTRO EMBED
        try:
            u = await bot.fetch_user(self.user_id)
            embed_dm = discord.Embed(
                title="❌・APPEAL RIFIUTATO - EMILIA RP 📌",
                description=f"Ciao <@{self.user_id}>... 😔\n\nIl tuo Ban Appeal è stato **RIFIUTATO**. ❌\n\nResti bannato per ora. Riprova tra 30 giorni. ⏰",
                color=0xFF0000
            )
            embed_dm.set_author(name="❌ Rifiutato", icon_url=GIF_RIFIUTA)
            embed_dm.set_image(url=GIF_RIFIUTA)
            embed_dm.set_thumbnail(url=GIF_RIFIUTA)
            embed_dm.set_footer(text="📌 Emilia RP", icon_url=GIF_RIFIUTA)
            await u.send(embed=embed_dm)
        except: pass
        await interaction.response.send_message("❌ Rifiutato! Bottoni tolti!", ephemeral=True)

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
