# ✂️ PLASTİK EL İŞİ BOTU
# Bu bot, evde plastik atıklarla yapılabilecek el işi fikirleri verir.

import random                      # Rastgele seçim yapmak için
import discord                     # Discord kütüphanesi
from discord.ext import commands   # Komut (command) sistemi için

# Botun mesajları okuyabilmesi için izinleri (intents) ayarlıyoruz
intents = discord.Intents.default()
intents.message_content = True

# Botu oluşturuyoruz: komutlar "!" ile başlayacak
bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

# Fikirleri bir listede (list) tutuyoruz
EL_ISI_FIKIRLERI = [
    "🌱 Pet şişeyi ortadan kes, alt kısmını saksı yap; kapağın altına delik açarak kendi kendini sulayan saksı elde et.",
    "🐦 Büyük bir pet şişenin yanlarına pencere aç, içine tahta kaşık geçir: kuş yemliği hazır!",
    "✏️ Şampuan şişesinin üst kısmını kes, renkli bantla süsle ve kalemlik olarak kullan.",
    "💡 Plastik kaşıkların sap kısmını kırıp yuvarlak tabanlı şişeye yapıştır: çiçek görünümlü abajur.",
    "🧸 Şişe kapaklarını renklerine göre ayırıp kartona yapıştırarak mozaik tablo yap.",
    "🐷 Pet şişeyi yatay koy, kapaklardan ayak, kartondan kulak yap: kumbara domuzcuk.",
    "🪴 Yoğurt kaplarını ip ile bağlayıp duvara asılan dikey bahçe oluştur.",
    "🎁 Pet şişenin dip kısımlarını birleştirip fermuarla bağlayarak küçük bir cüzdan yap.",
]


# Bot açıldığında terminale mesaj yazar
@bot.event
async def on_ready():
    print(f"{bot.user} olarak giriş yapıldı!")


# !yardim → Komutları gösterir
@bot.command()
async def yardim(ctx):
    await ctx.send(
        "✂️ **El İşi Bot Komutları**\n"
        "`!elisi` → Rastgele bir plastik el işi fikri verir\n"
        "`!hepsi` → Tüm fikirleri listeler"
    )


# !elisi → Listeden rastgele bir fikir seçer
@bot.command()
async def elisi(ctx):
    fikir = random.choice(EL_ISI_FIKIRLERI)   # Rastgele bir eleman seç
    await ctx.send(f"✂️ **Bugünün el işi fikri:**\n{fikir}")


# !hepsi → Tüm fikirleri numaralandırarak yazar
@bot.command()
async def hepsi(ctx):
    mesaj = "📋 **Tüm el işi fikirleri:**\n"
    # enumerate: hem sıra numarasını hem de elemanı verir
    for i, fikir in enumerate(EL_ISI_FIKIRLERI, start=1):
        mesaj += f"{i}. {fikir}\n"
    await ctx.send(mesaj)


# Yanlış komut yazılırsa kullanıcıyı uyarır
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        await ctx.send("Böyle bir komut yok. Komutları görmek için `!yardim` yaz.")
    else:
        raise error


# Botu başlatır (kendi token'ını yaz)
bot.run("BURAYA_TOKEN_YAZ")
