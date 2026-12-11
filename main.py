import discord
from discord.ext import commands
import os

TOKEN = os.getenv("DISCORD_TOKEN")
CANALE_LOG_APPEAL = 1580845685262123030

intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

# ===== 20 GIF =====
GIF_LIST = [
    "https://media.giphy.com/media/3o7aD2saalBwwftBIY/giphy.gif",
    "https://media.giphy.com/media/l0HlBO7eyXzSZkJri/giphy.gif",
    "https://media.giphy.com/media/26tknCqiJrBQGbxqY/giphy.gif",
    "https://media.giphy.com/media/9Y5BbDSkSTiY8/giphy.gif",
    "https://media.giphy.com/media/3o7aD2saalBwwftBIY/giphy.gif",
    "https://media.giphy.com/media/l0HlBO7eyXzSZkJri/giphy.gif",
    "https://media.giphy.com/media/26tknCqiJrBQGbxqY/giphy.gif",
    "https://media.giphy.com/media/9Y5BbDSkSTiY8/giphy.gif",
    "https://media.giphy.com/media/3o7aD2saalBwwftBIY/giphy.gif",
    "https://media.giphy.com/media/l0HlBO7eyXzSZkJri/giphy.gif",
    "https://media.giphy.com/media/26tknCqiJrBQGbxqY/giphy.gif",
    "https://media.giphy.com/media/9Y5BbDSkSTiY8/giphy.gif",
    "https://media.giphy.com/media/3o7aD2saalBwwftBIY/giphy.gif",
    "https://media.giphy.com/media/l0HlBO7eyXzSZkJri/giphy.gif",
    "https://media.giphy.com/media/26tknCqiJrBQGbxqY/giphy.gif",
    "https://media.giphy.com/media/9Y5BbDSkSTiY8/giphy.gif",
    "https://media.giphy.com/media/3o7aD2saalBwwftBIY/giphy.gif",
    "https://media.giphy.com/media/l0HlBO7eyXzSZkJri/giphy.gif",
    "https://media.giphy.com/media/26tknCqiJrBQGbxqY/giphy.gif",
    "https://media.giphy.com/media/9Y5BbDSkSTiY8/giphy.gif",
]

GIF_PANELLO = GIF_LIST[0]
GIF_DRAGON = GIF_LIST[1]
GIF_OK = GIF_LIST[2]
GIF_NO = GIF_LIST[3]

# ===== PANNELLO - TESTO LUNGO + BOTTONE =====
def embed_pannello():
    embed = discord.Embed(
        title="📌・BAN APPEAL - EMILIA RP 🐉✨",
        description=(
            "Sei stato bannato da **Emilia RP**? 🐉✨\n\n"
            "Non ti preoccupare! Puoi chiedere una seconda possibilità! 💖\n\n"
            "Emilia RP è una delle migliori città RP su Roblox! 🏙️✨\n"
            "Qui puoi lavorare, comprare case, macchine, fare amici, entrare in gang, diventare poliziotto, medico e tanto altro! 🎮🔥\n\n"
            "Se sei stato bannato, forse hai fatto un errore... capita a tutti! 🙏\n"
            "Ma noi di Emilia RP crediamo nelle seconde possibilità! 💖\n\n"
            "📌 **COME FUNZIONA?**\n"
            "1️⃣ Premi il bottone **📌 FAI APPELLO** qui sotto!\n"
            "2️⃣ Scrivi il tuo **Nome Discord**\n"
            "3️⃣ Scrivi il tuo **Nome Roblox**\n"
            "4️⃣ Scrivi **Perche vuoi essere sbannato?** Spiega bene!\n"
            "5️⃣ Premi **Invia**!\n\n"
            "👮 **LO STAFF:**\n"
            "Lo staff leggerà la tua richiesta nel canale Log Appeal! 📜\n"
            "Controllerà cosa hai fatto, perché sei stato bannato, e se meriti di tornare!\n"
            "Risposta in **24-48 ore**! ⏰\n\n"
            "🐉 **IL DRAGO DI EMILIA RP:**\n"
            "Il drago di Emilia ti guarda e ti protegge! 🐉🔥\n"
            "Se sei sincero, lui ti aiuterà a tornare! ✨\n\n"
            "⚠️ **REGOLE APPEAL:**\n"
            "⚠️ Non mentire! Se menti, resti bannato!\n"
            "⚠️ Non spammare! Un solo appeal!\n"
            "⚠️ Non insultare lo staff!\n"
            "⚠️ Scrivi in italiano e spiega bene!\n\n"
            "✨ **EMILIA RP TI ASPETTA!**\n"
            "La città ti aspetta! I tuoi amici ti aspettano! 💖\n"
            "Fai il tuo appeal ora e torna a giocare con noi! 🎉🐉✨\n\n"
            "Premi **📌 FAI APPELLO** qui sotto! 👇"
        ),
        color=0xFF00FF
    )
    embed.add_field(name="🐉・Emilia RP", value="La migliore città RP! 🏙️✨", inline=False)
    embed.add_field(name="📌・Staff", value="Risposta in 24-48 ore! 👮", inline=False)
    embed.add_field(name="✨・Seconda Possibilità", value="Tutti meritano una seconda possibilità! 💖", inline=False)
    embed.set_image(url=GIF_PANELLO)
    embed.set_thumbnail(url=GIF_DRAGON)
    embed.set_footer(text="📌 Emilia RP • Ban Appeal • 🐉 Dragon")
    return embed

class AppealModal(discord.ui.Modal, title="Ban Appeal"):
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
        embed.set_image(url=GIF_DRAGON)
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
            embed1 = discord.Embed(
                title="✅・SEI STATO ACCETTATO! - EMILIA RP 🐉✨",
                description=f"Ciao <@{self.user_id}>! 🎉🐉✨\n\nIl tuo Ban Appeal è stato ACCETTATO! Sei SBANNATO! Puoi tornare in Emilia RP! Rispetta le regole! Divertiti! Benvenuto di nuovo! 💖🏠🎮✨",
                color=0x00FF00
            )
            embed1.set_image(url=GIF_OK)
            await u.send(embed=embed1)
            for g in GIF_LIST[:5]:
                e = discord.Embed(color=0x00FF00)
                e.set_image(url=g)
                await u.send(embed=e)
        except: pass
        await interaction.response.send_message("✅ Accettato!", ephemeral=True)

    @discord.ui.button(label="Rifiuta", style=discord.ButtonStyle.red, emoji="❌")
    async def rifiuta(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not interaction.user.guild_permissions.ban_members:
            await interaction.response.send_message("❌ Solo staff!", ephemeral=True)
            return
        try:
            u = await bot.fetch_user(self.user_id)
            embed1 = discord.Embed(
                title="❌・APPEAL RIFIUTATO - EMILIA RP 🐉",
                description=f"Ciao <@{self.user_id}>... 😔 Il tuo appeal è stato RIFIUTATO. Resti bannato. Riprova tra 30 giorni. Non spammare staff. 💔🐉",
                color=0xFF0000
            )
            embed1.set_image(url=GIF_NO)
            await u.send(embed=embed1)
            for g in GIF_LIST[:5]:
                e = discord.Embed(color=0xFF0000)
                e.set_image(url=g)
                await u.send(embed=e)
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
    # PANNELLO CON BOTTONE + TESTO LUNGO
    await interaction.channel.send(embed=embed_pannello(), view=PanelView())
    # + 20 GIF SOTTO IL PANNELLO!
    for g in GIF_LIST:
        e = discord.Embed(color=0xFF00FF)
        e.set_image(url=g)
        await interaction.channel.send(embed=e)
    await interaction.response.send_message("✅ Pannello mandato con 20 GIF!", ephemeral=True)

bot.run(TOKEN)
