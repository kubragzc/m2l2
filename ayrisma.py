# ⏳ AYRIŞMA SÜRESİ BOTU
# Bu bot, bir eşyanın doğada ne kadar sürede ayrıştığını söyler.

import discord                     # Discord kütüphanesi
from discord.ext import commands   # Komut (command) sistemi için

# Botun mesajları okuyabilmesi için izinleri (intents) ayarlıyoruz
intents = discord.Intents.default()
intents.message_content = True

# Botu oluşturuyoruz: komutlar "!" ile başlayacak
bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)


# Türkçe harfleri doğru küçültür: "PET ŞİŞE" → "pet şişe"
def normalize(metin):
    metin = metin.replace("İ", "i").replace("I", "ı")
    return metin.lower().strip()   # Küçük harfe çevir, baştaki/sondaki boşlukları sil


# Sözlük (dictionary): eşya → yaklaşık ayrışma süresi
AYRISMA_SURELERI = {
    "muz kabuğu": "2 - 5 hafta",
    "elma": "1 - 2 ay",
    "portakal kabuğu": "yaklaşık 6 ay",
    "gazete": "yaklaşık 6 hafta",
    "karton": "yaklaşık 2 ay",
    "pamuklu tişört": "2 - 5 ay",
    "yün çorap": "1 - 5 yıl",
    "sigara izmariti": "1 - 10 yıl",
    "süt kutusu": "yaklaşık 5 yıl",
    "plastik poşet": "10 - 20 yıl (parçalanır ama mikroplastik olarak kalır)",
    "konserve kutusu": "yaklaşık 50 yıl",
    "alüminyum kutu": "80 - 200 yıl",
    "pil": "yaklaşık 100 yıl",
    "plastik pipet": "yaklaşık 200 yıl",
    "pet şişe": "yaklaşık 450 yıl",
    "bebek bezi": "yaklaşık 500 yıl",
    "strafor": "500 yıldan fazla",
    "cam şişe": "1 milyon yıl ya da daha fazla",
}


# Bot açıldığında terminale mesaj yazar
@bot.event
async def on_ready():
    print(f"{bot.user} olarak giriş yapıldı!")


# !yardim → Komutları gösterir
@bot.command()
async def yardim(ctx):
    await ctx.send(
        "⏳ **Ayrışma Süresi Bot Komutları**\n"
        "`!ayrisma <eşya>` → Eşyanın doğada ne kadar sürede ayrıştığını söyler\n"
        "`!liste` → Botun tanıdığı eşyaları gösterir"
    )


# !ayrisma <eşya> → Eşyanın ayrışma süresini söyler
# "*," sayesinde "pet şişe" gibi iki kelimelik eşyalar tek parça alınır
@bot.command()
async def ayrisma(ctx, *, esya=None):
    # Kullanıcı eşya yazmadıysa örnek göster
    if esya is None:
        await ctx.send("Lütfen bir eşya yaz. Örnek: `!ayrisma pet şişe`")
        return

    esya = normalize(esya)

    # Eşya sözlükte varsa süreyi gönder
    if esya in AYRISMA_SURELERI:
        sure = AYRISMA_SURELERI[esya]
        await ctx.send(f"⏳ **{esya.title()}** doğada **{sure}** içinde ayrışır.")
    else:
        await ctx.send(f"'{esya}' için ayrışma süresini bilmiyorum 😕 `!liste` ile bakabilirsin.")


# !liste → Sözlükteki tüm eşyaları alfabetik sırayla yazar
@bot.command()
async def liste(ctx):
    esyalar = ", ".join(sorted(AYRISMA_SURELERI.keys()))
    await ctx.send(f"📋 **Tanıdığım eşyalar:** {esyalar}")


# Yanlış komut yazılırsa kullanıcıyı uyarır
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        await ctx.send("Böyle bir komut yok. Komutları görmek için `!yardim` yaz.")
    else:
        raise error


# Botu başlatır (kendi token'ını yaz)
bot.run("BURAYA_TOKEN_YAZ")
