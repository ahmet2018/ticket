import discord
from discord.ext import commands
from discord import app_commands
from keep_alive import keep_alive
import os
import asyncio

# Bot yapılandırması
TOKEN = os.getenv("DISCORD_TOKEN")
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

class TicketBot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        await self.tree.sync()
        print(f"Slash komutları senkronize edildi.")

bot = TicketBot()

class TicketDropdown(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(label="Şikayet & Soru", description="Bir şikayetiniz veya sorunuz varsa seçin.", emoji="❓"),
            discord.SelectOption(label="Partnerlik", description="Partnerlik görüşmeleri için seçin.", emoji="🤝"),
            discord.SelectOption(label="Yetkili Alım", description="Ekibimize katılmak için başvurun.", emoji="👮"),
            discord.SelectOption(label="Ödeme", description="Ödeme işlemleri ve sorunları için seçin.", emoji="💳"),
        ]
        super().__init__(placeholder="Bir kategori seçin...", min_values=1, max_values=1, options=options, custom_id="ticket_select")

    async def callback(self, interaction: discord.Interaction):
        category_name = self.values[0]
        guild = interaction.guild
        user = interaction.user

        # Ticket kanalı oluşturma
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            user: discord.PermissionOverwrite(read_messages=True, send_messages=True, attach_files=True, embed_links=True),
            guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)
        }

        channel = await guild.create_text_channel(
            name=f"ticket-{user.name}",
            overwrites=overwrites,
            topic=f"{user.id} | {category_name}"
        )

        embed = discord.Embed(
            title="Destek Talebi Açıldı",
            description=f"Merhaba {user.mention}, **{category_name}** kategorisinde bir destek talebi oluşturdun. Yetkililer yakında ilgilenecektir.",
            color=discord.Color.green()
        )
        
        view = CloseTicketView()
        await channel.send(embed=embed, view=view)
        await interaction.response.send_message(f"Ticket kanalın oluşturuldu: {channel.mention}", ephemeral=True)

        # Loglama
        log_channel_id = os.getenv("LOG_CHANNEL_ID")
        if log_channel_id:
            try:
                log_channel = bot.get_channel(int(log_channel_id))
                if log_channel:
                    log_embed = discord.Embed(
                        title="Yeni Ticket Açıldı",
                        description=f"**Kullanıcı:** {user.mention} ({user.id})\n**Kategori:** {category_name}\n**Kanal:** {channel.mention}",
                        color=discord.Color.blue()
                    )
                    await log_channel.send(embed=log_embed)
            except:
                pass

class CloseTicketView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Ticket'ı Kapat", style=discord.ButtonStyle.red, custom_id="close_ticket")
    async def close_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("Ticket 5 saniye içinde siliniyor...", ephemeral=False)
        
        # Loglama (Kapatma)
        log_channel_id = os.getenv("LOG_CHANNEL_ID")
        if log_channel_id:
            try:
                log_channel = bot.get_channel(int(log_channel_id))
                if log_channel:
                    topic_parts = interaction.channel.topic.split(" | ")
                    user_id = topic_parts[0] if len(topic_parts) > 0 else "Bilinmiyor"
                    category = topic_parts[1] if len(topic_parts) > 1 else "Bilinmiyor"
                    log_embed = discord.Embed(
                        title="Ticket Kapatıldı",
                        description=f"**Kapatan:** {interaction.user.mention}\n**Sahibi ID:** {user_id}\n**Kategori:** {category}",
                        color=discord.Color.red()
                    )
                    await log_channel.send(embed=log_embed)
            except:
                pass
        
        await asyncio.sleep(5)
        await interaction.channel.delete()

class TicketPanelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(TicketDropdown())

@bot.tree.command(name="ticket-setup", description="Ticket panelini kurar.")
@app_commands.describe(kanal="Panelin kurulacağı kanal", log_kanali="Logların gideceği kanal")
async def ticket_setup(interaction: discord.Interaction, kanal: discord.abc.GuildChannel, log_kanali: discord.abc.GuildChannel):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bu komutu kullanmak için Yönetici yetkisine sahip olmalısın!", ephemeral=True)
        return

    embed = discord.Embed(
        title="Destek Sistemi",
        description="Destek talebi oluşturmak için aşağıdaki menüden bir kategori seçin.",
        color=discord.Color.blue()
    )
    
    await kanal.send(embed=embed, view=TicketPanelView())
    await interaction.response.send_message(f"Panel {kanal.mention} kanalına kuruldu. Log kanalı olarak {log_kanali.mention} belirlendi. (Not: Botu Render'da çalıştırırken LOG_CHANNEL_ID environment variable'ını {log_kanali.id} yapmayı unutmayın!)", ephemeral=True)

@bot.event
async def on_ready():
    print(f'Bot giriş yaptı: {bot.user.name}')
    # Keep alive sunucusunu başlat
    keep_alive()

if __name__ == "__main__":
    if TOKEN:
        bot.run(TOKEN)
    else:
        print("HATA: DISCORD_TOKEN bulunamadı!")
