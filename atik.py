# ♻️ ATIK AYRIŞTIRMA BOTU
# Bu bot, bir eşyanın çöpe mi yoksa geri dönüşüme mi atılacağını söyler.

import discord                     # Discord kütüphanesi
from discord.ext import commands   # Komut (command) sistemi için

# Botun mesajları okuyabilmesi için izinleri (intents) ayarlıyoruz
intents = discord.Intents.default()
intents.message_content = True

# Botu oluşturuyoruz: komutlar "!" ile başlayacak
bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)


# Türkçe harfleri doğru küçültür: "PİL" → "pil"
def normalize(metin):
    metin = metin.replace("İ", "i").replace("I", "ı")
    return metin.lower().strip()   # Küçük harfe çevir, baştaki/sondaki boşlukları sil


# Sözlük (dictionary): eşya → (atılacağı kutu, ipucu)
ATIK_REHBERI = {
    "pet şişe": ("♻️ Geri dönüşüm (plastik)", "İçini boşalt, sıkıştır ve kapağıyla birlikte at."),
    "plastik poşet": ("♻️ Geri dönüşüm (plastik)", "Temiz ve kuru olmalı; mümkünse tekrar kullan."),
    "cam şişe": ("♻️ Cam kumbarası", "Kapağını çıkar, kırık camları kağıda sararak at."),
    "kavanoz": ("♻️ Cam kumbarası", "İçini durula, metal kapağını metal atıklara ayır."),
    "gazete": ("♻️ Geri dönüşüm (kağıt)", "Islak veya yağlı değilse kağıt kutusuna."),
    "karton": ("♻️ Geri dönüşüm (kağıt)", "Kutuları katlayarak yer kaplamasını azalt."),
    "pizza kutusu": ("🗑️ Çöp kutusu", "Yağ bulaşmış kağıt geri dönüştürülemez; temiz kısmını kesip kağıda ayırabilirsin."),
    "konserve kutusu": ("♻️ Geri dönüşüm (metal)", "İçini durula, kapağı içine bastırarak at."),
    "alüminyum kutu": ("♻️ Geri dönüşüm (metal)", "Ezerek at, yer kazandırır."),
    "pil": ("⚠️ Atık pil kutusu", "Asla çöpe atma! Marketlerdeki atık pil kutularına bırak."),
    "ampul": ("⚠️ Özel atık", "Elektronik atık toplama noktalarına götür."),
    "telefon": ("⚠️ Elektronik atık (e-waste)", "Belediye veya mağazaların e-atık noktalarına teslim et."),
    "yemek artığı": ("🌿 Organik atık / kompost", "Kompost yapabilir ya da organik atık kutusuna atabilirsin."),
    "muz kabuğu": ("🌿 Organik atık / kompost", "Kompost için harika bir malzemedir."),
    "peçete": ("🗑️ Çöp kutusu", "Kirli kağıt ürünleri geri dönüştürülemez."),
    "bebek bezi": ("🗑️ Çöp kutusu", "Geri dönüştürülemez."),
    "sigara izmariti": ("🗑️ Çöp kutusu", "Söndürdükten sonra çöpe at; asla yere atma."),
    "kırık seramik": ("🗑️ Çöp kutusu", "Seramik cam kumbarasına atılmaz!"),
    "kullanılmış yağ": ("⚠️ Atık yağ toplama", "Lavaboya dökme; şişeye doldurup toplama noktasına götür."),
}


# Bot açıldığında terminale mesaj yazar
@bot.event
async def on_ready():
    print(f"{bot.user} olarak giriş yapıldı!")


# !yardim → Komutları gösterir
@bot.command()
async def yardim(ctx):
    await ctx.send(
        "♻️ **Atık Ayrıştırma Bot Komutları**\n"
        "`!atik <eşya>` → Eşyanın hangi kutuya atılacağını söyler\n"
        "`!liste` → Botun tanıdığı eşyaları gösterir"
    )


# !atik <eşya> → Eşyanın hangi kutuya gideceğini söyler
# "*," sayesinde "pet şişe" gibi iki kelimelik eşyalar tek parça alınır
@bot.command()
async def atik(ctx, *, esya=None):
    # Kullanıcı eşya yazmadıysa örnek göster
    if esya is None:
        await ctx.send("Lütfen bir eşya yaz. Örnek: `!atik pet şişe`")
        return

    esya = normalize(esya)

    # Eşya sözlükte varsa bilgiyi gönder
    if esya in ATIK_REHBERI:
        kutu, ipucu = ATIK_REHBERI[esya]   # Demeti (tuple) iki değişkene ayır
        await ctx.send(f"**{esya.title()}** → {kutu}\n💡 {ipucu}")
    else:
        await ctx.send(f"'{esya}' hakkında bilgim yok 😕 Tanıdığım eşyalar için `!liste` yaz.")


# !liste → Sözlükteki tüm eşyaları alfabetik sırayla yazar
@bot.command()
async def liste(ctx):
    esyalar = ", ".join(sorted(ATIK_REHBERI.keys()))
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
