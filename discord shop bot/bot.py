import discord
from discord.ext import commands
from datetime import datetime
import os

# ══════════════════════════════════════
# USTAWIENIA
# ══════════════════════════════════════
DISCORD_TOKEN = "MTQ1MTU5MjA5ODk2Nzk3ODE0OA.G18LfP.aMUnqivulWTa57HG4WOlekr1jLjWcNPf9k0wCs"
CHANNEL_ID = 1470165240061628590
LOG_CHANNEL_ID = None

# WŁAŚCICIELE — WPISZ SWOJE ID I ID KOLEGI
OWNER_IDS = [
    1108024656755171408,  # ← Twoje Discord ID
    1331219026201940040,  # ← ID kolegi
]

# ══════════════════════════════════════
# OBRAZKI
# ══════════════════════════════════════
BANNER_URL = "https://cdn.discordapp.com/attachments/1343257773751926915/1470797789611950172/content.png?ex=698dec2f&is=698c9aaf&hm=84db8b1f866dbf7f41c8b02e9567b40c43c6046bc255258e2d353809ad1ccddb&"
LOGO_URL = "https://cdn.discordapp.com/attachments/1343257773751926915/1470797789611950172/content.png?ex=698dec2f&is=698c9aaf&hm=84db8b1f866dbf7f41c8b02e9567b40c43c6046bc255258e2d353809ad1ccddb&"

# ══════════════════════════════════════
# KOLORY
# ══════════════════════════════════════
MAIN_COLOR = 0xFF0000
DARK_RED = 0x8B0000
WARNING_COLOR = 0xFF6B6B
ERROR_COLOR = 0x660000

# ══════════════════════════════════════
# KATEGORIE
# ══════════════════════════════════════
CATEGORIES = {
    "streaming": {"name": "STREAMING & MEDIA", "emoji": "🎵"},
    "gaming": {"name": "GAMING", "emoji": "🎮"},
    "social": {"name": "SOCIAL MEDIA", "emoji": "💬"},
}

# ══════════════════════════════════════
# PRODUKTY
# ══════════════════════════════════════
PRODUCTS = [
    {
        "id": "spotify_1m",
        "name": "Spotify Premium",
        "emoji": "🟢",
        "category": "streaming",
        "description": "Spotify Premium na Twoje konto",
        "details": ["▸ Brak reklam", "▸ Pobieranie muzyki offline", "▸ Najwyższa jakość audio", "▸ Działa na wszystkich urządzeniach"],
        "duration": "1 miesiąc",
        "price": 15.00,
        "original_price": 23.99,
        "currency": "PLN",
        "stock": 10,
        "delivery": "Automatyczna (1-5 min)",
        "popular": True,
    },
    {
        "id": "capcut_pro",
        "name": "CapCut Pro",
        "emoji": "🎬",
        "category": "streaming",
        "description": "CapCut Pro - profesjonalna edycja wideo",
        "details": ["▸ Wszystkie efekty Premium", "▸ Eksport bez znaku wodnego", "▸ Zaawansowane narzędzia AI", "▸ Priorytetowe renderowanie"],
        "duration": "1 miesiąc",
        "price": 19.99,
        "original_price": 34.99,
        "currency": "PLN",
        "stock": 5,
        "delivery": "Automatyczna (1-5 min)",
        "popular": False,
    },
    {
        "id": "discord_nitro",
        "name": "Discord Nitro",
        "emoji": "🟣",
        "category": "social",
        "description": "Discord Nitro - pełna wersja",
        "details": ["▸ Animowane awatary i banery", "▸ 100MB upload", "▸ Emoji z każdego serwera", "▸ 2x Server Boosty"],
        "duration": "1 miesiąc",
        "price": 14.99,
        "original_price": 39.99,
        "currency": "PLN",
        "stock": 25,
        "delivery": "Kod podarunkowy (1-10 min)",
        "popular": True,
    },
    {
        "id": "robux_1000",
        "name": "1000 Robux",
        "emoji": "🔶",
        "category": "gaming",
        "description": "1000 Robuxów na Twoje konto Roblox",
        "details": ["▸ Doładowanie na konto", "▸ Możliwość zakupu przedmiotów", "▸ Wsparcie Game Passów", "▸ Bezpieczna transakcja"],
        "duration": "Jednorazowo",
        "price": 25.00,
        "original_price": 44.99,
        "currency": "PLN",
        "stock": 30,
        "delivery": "Ręczna (do 24h)",
        "popular": False,
    },
    {
        "id": "steam_accounts",
        "name": "Konta Steam z grami",
        "emoji": "🎮",
        "category": "gaming",
        "description": "Konta Steam z grami AAA",
        "details": ["▸ Gry AAA w zestawie", "▸ Pełny dostęp do konta", "▸ Zmiana danych logowania", "▸ Gwarancja działania"],
        "duration": "Na zawsze",
        "price": 29.99,
        "original_price": 89.99,
        "currency": "PLN",
        "stock": 15,
        "delivery": "Ręczna (do 24h)",
        "popular": False,
    },
]

orders = {}
order_counter = 1000


def get_product_by_id(product_id):
    for product in PRODUCTS:
        if product["id"] == product_id:
            return product
    return None


def calculate_discount(original, current):
    if original <= 0:
        return 0
    return int(((original - current) / original) * 100)


# ══════════════════════════════════════
# BOT
# ══════════════════════════════════════
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)


# ══════════════════════════════════════
# EMBEDY SKLEPU (banner na górze + sklep)
# ══════════════════════════════════════
def build_shop_embeds():
    banner_embed = discord.Embed(color=MAIN_COLOR)
    banner_embed.set_image(url=BANNER_URL)

    shop_embed = discord.Embed(title="", description="", color=MAIN_COLOR)
    shop_embed.set_author(
        name="❖  K N S   S H O P  •  DIGITAL STORE  ❖",
        icon_url=LOGO_URL,
    )
    shop_embed.description = (
        "\n❖ **Najlepsze ceny cyfrowych produktów**\n\n"
        "> 🔴 Szybka dostawa\n"
        "> 🔴 Bezpieczne płatności\n"
        "> 🔴 Wsparcie 24/7\n"
        "> 🔴 Gwarancja na każdy produkt\n"
        "\n"
        "```\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n```"
    )

    for cat_id, cat_info in CATEGORIES.items():
        products_in_cat = [p for p in PRODUCTS if p["category"] == cat_id]
        if not products_in_cat:
            continue

        product_lines = []
        for p in products_in_cat:
            discount = calculate_discount(p.get("original_price", 0), p["price"])
            stock_indicator = "🔴" if p["stock"] > 10 else "🟠" if p["stock"] > 0 else "⚫"
            popular_tag = " **`🔥 POPULAR`**" if p.get("popular") else ""

            if discount > 0:
                product_lines.append(
                    f"**┃** {p['emoji']} **{p['name']}**{popular_tag}\n"
                    f"**┃** ┗━ ~~{p['original_price']:.2f} zł~~ ➜ "
                    f"**{p['price']:.2f} zł** "
                    f"**`-{discount}%`** {stock_indicator}"
                )
            else:
                product_lines.append(
                    f"**┃** {p['emoji']} **{p['name']}**{popular_tag}\n"
                    f"**┃** ┗━ **{p['price']:.2f} zł** {stock_indicator}"
                )

        shop_embed.add_field(
            name=f"```{cat_info['emoji']}  {cat_info['name']}```",
            value="\n".join(product_lines) + "\n** **",
            inline=False,
        )

    shop_embed.add_field(
        name="",
        value=(
            "```\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n```\n"
            "🔴 **W magazynie** • 🟠 **Kończy się** • ⚫ **Brak**\n\n"
            "⬇️ **Wybierz produkt z menu poniżej** ⬇️"
        ),
        inline=False,
    )

    shop_embed.set_footer(text="❖ KNS Shop • Premium Digital Store ❖", icon_url=LOGO_URL)
    shop_embed.timestamp = datetime.now()

    return [banner_embed, shop_embed]


# ══════════════════════════════════════
# EMBED PRODUKTU
# ══════════════════════════════════════
def build_product_embed(product, user):
    discount = calculate_discount(product.get("original_price", 0), product["price"])

    embed = discord.Embed(
        title=f"❖ {product['emoji']} {product['name']}",
        description=f"```\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n```\n*{product['description']}*",
        color=MAIN_COLOR,
    )
    embed.set_author(name="❖ KNS Shop ❖", icon_url=LOGO_URL)

    details_text = "\n".join([f"🔴 {d.replace('▸ ', '')}" for d in product.get("details", [])])
    embed.add_field(name="❖ Co otrzymujesz", value=details_text or "Brak", inline=False)

    if discount > 0:
        price_text = (
            f"~~{product['original_price']:.2f} {product['currency']}~~\n"
            f"# 💰 {product['price']:.2f} {product['currency']}\n"
            f"**`🔥 Oszczędzasz {discount}%`**"
        )
    else:
        price_text = f"# 💰 {product['price']:.2f} {product['currency']}"

    embed.add_field(name="❖ Cena", value=price_text, inline=True)

    stock_emoji = "🔴" if product["stock"] > 10 else "🟠" if product["stock"] > 0 else "⚫"
    stock_text = f"{stock_emoji} `{product['stock']}` szt." if product["stock"] > 0 else "⚫ **WYPRZEDANE**"

    embed.add_field(
        name="❖ Informacje",
        value=(
            f"⏱️ **Czas:** {product.get('duration', 'N/A')}\n"
            f"🚚 **Dostawa:** {product.get('delivery', 'N/A')}\n"
            f"📦 **Stock:** {stock_text}"
        ),
        inline=True,
    )

    embed.set_footer(text=f"❖ KNS Shop • {user.name} ❖", icon_url=LOGO_URL)
    embed.timestamp = datetime.now()
    return embed


# ══════════════════════════════════════
# EMBED ZAMÓWIENIA
# ══════════════════════════════════════
def build_order_embed(order_id, product, user):
    embed = discord.Embed(
        title="❖ Potwierdzenie zamówienia",
        description=(
            f"```ansi\n"
            f"\u001b[1;31m┏━━━━━━━━━━━━━━━━━━━━━━━━━┓\n"
            f"┃   ZAMÓWIENIE: {order_id}    ┃\n"
            f"┗━━━━━━━━━━━━━━━━━━━━━━━━━┛\n"
            f"```"
        ),
        color=MAIN_COLOR,
    )
    embed.set_author(name="❖ KNS Shop ❖", icon_url=LOGO_URL)
    embed.add_field(name="🔴 Produkt", value=f"{product['emoji']} **{product['name']}**", inline=True)
    embed.add_field(name="🔴 Kwota", value=f"**{product['price']:.2f} {product['currency']}**", inline=True)
    embed.add_field(name="🔴 Dostawa", value=product.get("delivery", "N/A"), inline=True)
    embed.add_field(
        name="❖ Następne kroki",
        value=(
            "```\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n```\n"
            "**1.** 📩 Stwórz ticket\n"
            "**2.** 🔢 Podaj numer zamówienia\n"
            "**3.** 💳 Dokonaj płatności\n"
            "**4.** ✅ Odbierz produkt!"
        ),
        inline=False,
    )
    embed.add_field(
        name="❖ Metody płatności",
        value=(
            "```\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n```\n"
            "🔴 **BLIK** — Natychmiastowo\n"
            "🔴 **Przelew** — Do 1h\n"
            "🔴 **PayPal** — Natychmiastowo\n"
            "🔴 **Krypto** — Do 30min"
        ),
        inline=False,
    )
    embed.set_footer(text=f"❖ KNS Shop • Zamówienie {order_id} ❖", icon_url=LOGO_URL)
    embed.timestamp = datetime.now()
    return embed


# ══════════════════════════════════════
# WIDOK SKLEPU
# ══════════════════════════════════════
class ShopView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(ProductDropdown())

    @discord.ui.button(label="📋 Regulamin", style=discord.ButtonStyle.danger, custom_id="btn_tos", row=1)
    async def tos_button(self, interaction, button):
        embed = discord.Embed(
            title="❖ Regulamin sklepu",
            description=(
                "```ansi\n\u001b[1;31m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n```\n\n"
                "🔴 **§1** Wszystkie produkty są cyfrowe\n\n"
                "🔴 **§2** Brak zwrotów po dostarczeniu\n\n"
                "🔴 **§3** Gwarancja na każdy produkt — **24h**\n\n"
                "🔴 **§4** Zakup = akceptacja regulaminu\n\n"
                "🔴 **§5** Zabrania się odsprzedawania\n\n"
                "🔴 **§6** Problemy? Napisz na wsparcie\n\n"
                "```ansi\n\u001b[1;31m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n```"
            ),
            color=MAIN_COLOR,
        )
        embed.set_author(name="❖ KNS Shop ❖", icon_url=LOGO_URL)
        await interaction.response.send_message(embed=embed, ephemeral=True)

    @discord.ui.button(label="💬 Wsparcie", style=discord.ButtonStyle.danger, custom_id="btn_support", row=1)
    async def support_button(self, interaction, button):
        embed = discord.Embed(
            title="❖ Wsparcie",
            description=(
                "```ansi\n\u001b[1;31m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n```\n\n"
                "🔴 **Discord DM** — Napisz do właściciela\n"
                "🔴 **Ticket** — Otwórz ticket na serwerze\n"
                "🔴 **Czas odpowiedzi** — do 1-2h\n\n"
                "```ansi\n\u001b[1;31m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n```"
            ),
            color=MAIN_COLOR,
        )
        embed.set_author(name="❖ KNS Shop ❖", icon_url=LOGO_URL)
        await interaction.response.send_message(embed=embed, ephemeral=True)


class ProductDropdown(discord.ui.Select):
    def __init__(self):
        options = []
        for p in PRODUCTS:
            discount = calculate_discount(p.get("original_price", 0), p["price"])
            desc = f"💰 {p['price']:.2f} PLN"
            if discount > 0:
                desc += f" | -{discount}%"
            if p["stock"] <= 0:
                desc += " | BRAK"
            elif p.get("popular"):
                desc += " | 🔥 HOT"
            options.append(
                discord.SelectOption(label=p["name"], description=desc, value=p["id"], emoji=p.get("emoji", "📦"))
            )
        super().__init__(
            placeholder="🔴 Wybierz produkt...",
            min_values=1, max_values=1,
            options=options,
            custom_id="persistent_shop_dropdown",
        )

    async def callback(self, interaction):
        product = get_product_by_id(self.values[0])
        if not product:
            await interaction.response.send_message("❌ Nie znaleziono!", ephemeral=True)
            return
        embed = build_product_embed(product, interaction.user)
        view = ProductActionView(product)
        await interaction.response.send_message(embed=embed, view=view, ephemeral=True)


# ══════════════════════════════════════
# PRZYCISKI PRODUKTU
# ══════════════════════════════════════
class ProductActionView(discord.ui.View):
    def __init__(self, product):
        super().__init__(timeout=120)
        self.product = product

    @discord.ui.button(label="🛒 KUP TERAZ", style=discord.ButtonStyle.danger)
    async def buy_button(self, interaction, button):
        if self.product["stock"] <= 0:
            embed = discord.Embed(title="⚫ Wyprzedane", description="Produkt niedostępny!", color=ERROR_COLOR)
            await interaction.response.send_message(embed=embed, ephemeral=True)
            return
        view = ConfirmPurchaseView(self.product)
        embed = discord.Embed(
            title="❖ Potwierdzenie zakupu",
            description=(
                "```ansi\n\u001b[1;31m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n```\n"
                f"Czy na pewno chcesz kupić?\n\n"
                f"🔴 **Produkt:** {self.product['emoji']} {self.product['name']}\n"
                f"🔴 **Cena:** {self.product['price']:.2f} {self.product['currency']}\n"
                f"🔴 **Dostawa:** {self.product.get('delivery', 'N/A')}\n\n"
                "```ansi\n\u001b[1;31m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n```"
            ),
            color=MAIN_COLOR,
        )
        embed.set_author(name="❖ KNS Shop ❖", icon_url=LOGO_URL)
        await interaction.response.send_message(embed=embed, view=view, ephemeral=True)

    @discord.ui.button(label="📋 Więcej info", style=discord.ButtonStyle.secondary)
    async def info_button(self, interaction, button):
        cat = CATEGORIES.get(self.product["category"], {})
        embed = discord.Embed(title=f"❖ {self.product['name']} — Szczegóły", color=DARK_RED)
        embed.set_author(name="❖ KNS Shop ❖", icon_url=LOGO_URL)
        embed.add_field(name="🔴 Kategoria", value=cat.get("name", "Inne"), inline=True)
        embed.add_field(name="🔴 Czas trwania", value=self.product.get("duration", "N/A"), inline=True)
        embed.add_field(name="🔴 Gwarancja", value="24 godziny", inline=True)
        embed.add_field(name="🔴 ID produktu", value=f"`{self.product['id']}`", inline=True)
        embed.add_field(name="🔴 Opis", value=self.product["description"], inline=False)
        embed.set_footer(text="❖ KNS Shop ❖", icon_url=LOGO_URL)
        await interaction.response.send_message(embed=embed, ephemeral=True)


# ══════════════════════════════════════
# POTWIERDZENIE ZAKUPU
# ══════════════════════════════════════
class ConfirmPurchaseView(discord.ui.View):
    def __init__(self, product):
        super().__init__(timeout=60)
        self.product = product

    @discord.ui.button(label="✅ POTWIERDZAM ZAKUP", style=discord.ButtonStyle.danger)
    async def confirm(self, interaction, button):
        global order_counter
        order_counter += 1
        order_id = f"KNS-{order_counter}"

        product = get_product_by_id(self.product["id"])
        if product and product["stock"] > 0:
            product["stock"] -= 1

        orders[order_id] = {
            "user_id": interaction.user.id,
            "user_name": str(interaction.user),
            "product_name": self.product["name"],
            "product_id": self.product["id"],
            "price": self.product["price"],
            "currency": self.product["currency"],
            "status": "oczekuje",
            "timestamp": datetime.now().isoformat(),
        }

        order_embed = build_order_embed(order_id, self.product, interaction.user)
        success_embed = discord.Embed(
            title="✅ Zamówienie złożone!",
            description=f"```ansi\n\u001b[1;31m❖ ZAMÓWIENIE: {order_id} ❖\n```\n📩 Szczegóły wysłane na **DM**!",
            color=MAIN_COLOR,
        )
        success_embed.set_author(name="❖ KNS Shop ❖", icon_url=LOGO_URL)
        await interaction.response.edit_message(embed=success_embed, view=None)

        try:
            await interaction.user.send(embed=order_embed)
        except discord.Forbidden:
            await interaction.followup.send(
                embed=discord.Embed(title="⚠️ Uwaga", description=f"Nie mogłem wysłać DM!\nNumer: **`{order_id}`**", color=WARNING_COLOR),
                ephemeral=True,
            )

        if LOG_CHANNEL_ID:
            log_ch = bot.get_channel(LOG_CHANNEL_ID)
            if log_ch:
                log_embed = discord.Embed(title=f"🔴 Nowe zamówienie — {order_id}", color=MAIN_COLOR)
                log_embed.set_author(name="❖ KNS Shop ❖", icon_url=LOGO_URL)
                log_embed.add_field(name="Klient", value=f"{interaction.user.mention}", inline=True)
                log_embed.add_field(name="Produkt", value=self.product["name"], inline=True)
                log_embed.add_field(name="ID", value=f"`{self.product['id']}`", inline=True)
                log_embed.add_field(name="Kwota", value=f"**{self.product['price']:.2f} PLN**", inline=True)
                log_embed.timestamp = datetime.now()
                await log_ch.send(embed=log_embed)

    @discord.ui.button(label="❌ ANULUJ", style=discord.ButtonStyle.secondary)
    async def cancel(self, interaction, button):
        embed = discord.Embed(title="❌ Anulowano", description="Zamówienie anulowane.", color=ERROR_COLOR)
        await interaction.response.edit_message(embed=embed, view=None)


# ══════════════════════════════════════
# KOMENDY ADMINA (!)
# ══════════════════════════════════════

@bot.command(name="order")
async def order_cmd(ctx, order_id: str = None):
    if ctx.author.id not in OWNER_IDS:
        await ctx.send("❌ Brak uprawnień!", delete_after=5)
        return
    if not order_id:
        await ctx.send("❌ Użycie: `!order KNS-1001`", delete_after=5)
        return
    order = orders.get(order_id)
    if not order:
        await ctx.send(f"❌ Nie znaleziono **`{order_id}`**", delete_after=5)
        return

    status_emoji = {"oczekuje": "🟠", "opłacone": "🟢", "zrealizowane": "✅", "anulowane": "⚫"}.get(order["status"], "⚪")
    embed = discord.Embed(title=f"❖ Zamówienie {order_id}", color=MAIN_COLOR)
    embed.set_author(name="❖ KNS Shop ❖", icon_url=LOGO_URL)
    embed.add_field(name="🔴 Status", value=f"{status_emoji} **{order['status'].upper()}**", inline=True)
    embed.add_field(name="🔴 Klient", value=f"{order['user_name']}\n`{order['user_id']}`", inline=True)
    embed.add_field(name="🔴 Produkt", value=f"**{order['product_name']}**\nID: `{order['product_id']}`", inline=True)
    embed.add_field(name="🔴 Kwota", value=f"**{order['price']:.2f} {order['currency']}**", inline=True)
    embed.add_field(name="🔴 Data", value=order["timestamp"][:19].replace("T", " "), inline=True)
    embed.set_footer(text="❖ KNS Shop ❖", icon_url=LOGO_URL)
    embed.timestamp = datetime.now()
    await ctx.send(embed=embed)


@bot.command(name="orders")
async def orders_cmd(ctx):
    if ctx.author.id not in OWNER_IDS:
        await ctx.send("❌ Brak uprawnień!", delete_after=5)
        return
    if not orders:
        await ctx.send("📋 Brak zamówień.")
        return
    embed = discord.Embed(title="❖ Wszystkie zamówienia", description=f"Łącznie: **{len(orders)}**", color=MAIN_COLOR)
    embed.set_author(name="❖ KNS Shop ❖", icon_url=LOGO_URL)
    for oid, data in list(orders.items())[-12:]:
        st = {"oczekuje": "🟠", "opłacone": "🟢", "zrealizowane": "✅", "anulowane": "⚫"}.get(data["status"], "⚪")
        embed.add_field(name=f"{st} {oid}", value=f"👤 {data['user_name']}\n📦 {data['product_name']}\n💰 {data['price']:.2f} PLN", inline=True)
    embed.set_footer(text="❖ KNS Shop ❖", icon_url=LOGO_URL)
    await ctx.send(embed=embed)


@bot.command(name="findorders")
async def findorders_cmd(ctx, product_id: str = None):
    if ctx.author.id not in OWNER_IDS:
        await ctx.send("❌ Brak uprawnień!", delete_after=5)
        return
    if not product_id:
        ids = "\n".join([f"▸ `{p['id']}` — {p['emoji']} {p['name']}" for p in PRODUCTS])
        embed = discord.Embed(title="❖ Dostępne ID produktów", description=f"Użycie: `!findorders <id>`\n\n{ids}", color=MAIN_COLOR)
        embed.set_author(name="❖ KNS Shop ❖", icon_url=LOGO_URL)
        await ctx.send(embed=embed)
        return

    found = {oid: data for oid, data in orders.items() if data["product_id"] == product_id}
    if not found:
        await ctx.send(f"❌ Brak zamówień dla **`{product_id}`**")
        return

    product = get_product_by_id(product_id)
    product_name = product["name"] if product else product_id
    embed = discord.Embed(title=f"❖ Zamówienia — {product_name}", description=f"Znaleziono **{len(found)}** zamówień", color=MAIN_COLOR)
    embed.set_author(name="❖ KNS Shop ❖", icon_url=LOGO_URL)
    for oid, data in list(found.items())[-15:]:
        st = {"oczekuje": "🟠", "opłacone": "🟢", "zrealizowane": "✅", "anulowane": "⚫"}.get(data["status"], "⚪")
        embed.add_field(name=f"{st} {oid}", value=f"👤 {data['user_name']}\n💰 {data['price']:.2f} PLN\n📅 {data['timestamp'][:10]}", inline=True)
    embed.set_footer(text="❖ KNS Shop ❖", icon_url=LOGO_URL)
    await ctx.send(embed=embed)


@bot.command(name="setstatus")
async def setstatus_cmd(ctx, order_id: str = None, status: str = None):
    if ctx.author.id not in OWNER_IDS:
        await ctx.send("❌ Brak uprawnień!", delete_after=5)
        return
    if not order_id or not status:
        await ctx.send("❌ Użycie: `!setstatus KNS-1001 opłacone`\nStatusy: `oczekuje` `opłacone` `zrealizowane` `anulowane`")
        return
    order = orders.get(order_id)
    if not order:
        await ctx.send(f"❌ Nie znaleziono **`{order_id}`**")
        return
    valid = ["oczekuje", "opłacone", "zrealizowane", "anulowane"]
    if status not in valid:
        await ctx.send(f"❌ Nieprawidłowy status!\nDostępne: `{'` `'.join(valid)}`")
        return
    old_status = order["status"]
    order["status"] = status
    old_e = {"oczekuje": "🟠", "opłacone": "🟢", "zrealizowane": "✅", "anulowane": "⚫"}.get(old_status, "⚪")
    new_e = {"oczekuje": "🟠", "opłacone": "🟢", "zrealizowane": "✅", "anulowane": "⚫"}.get(status, "⚪")
    embed = discord.Embed(title="✅ Status zmieniony", description=f"**{order_id}**\n\n{old_e} `{old_status}` ➜ {new_e} `{status}`", color=MAIN_COLOR)
    embed.set_author(name="❖ KNS Shop ❖", icon_url=LOGO_URL)
    await ctx.send(embed=embed)


@bot.command(name="stock")
async def stock_cmd(ctx):
    if ctx.author.id not in OWNER_IDS:
        await ctx.send("❌ Brak uprawnień!", delete_after=5)
        return
    embed = discord.Embed(title="❖ Stan magazynu", color=MAIN_COLOR)
    embed.set_author(name="❖ KNS Shop ❖", icon_url=LOGO_URL)
    for p in PRODUCTS:
        s = "🔴" if p["stock"] > 10 else "🟠" if p["stock"] > 0 else "⚫"
        embed.add_field(name=f"{p['emoji']} {p['name']}", value=f"{s} `{p['stock']}` szt. — **{p['price']:.2f} PLN**\nID: `{p['id']}`", inline=False)
    embed.set_footer(text="❖ KNS Shop ❖", icon_url=LOGO_URL)
    embed.timestamp = datetime.now()
    await ctx.send(embed=embed)


@bot.command(name="addstock")
async def addstock_cmd(ctx, product_id: str = None, amount: int = None):
    if ctx.author.id not in OWNER_IDS:
        await ctx.send("❌ Brak uprawnień!", delete_after=5)
        return
    if not product_id or amount is None:
        await ctx.send("❌ Użycie: `!addstock spotify_1m 10`")
        return
    product = get_product_by_id(product_id)
    if not product:
        await ctx.send("❌ Nie znaleziono produktu!")
        return
    product["stock"] += amount
    await ctx.send(f"✅ **{product['name']}** — stock: `{product['stock']}` szt.")


@bot.command(name="setprice")
async def setprice_cmd(ctx, product_id: str = None, price: float = None):
    if ctx.author.id not in OWNER_IDS:
        await ctx.send("❌ Brak uprawnień!", delete_after=5)
        return
    if not product_id or price is None:
        await ctx.send("❌ Użycie: `!setprice spotify_1m 12.99`")
        return
    product = get_product_by_id(product_id)
    if not product:
        await ctx.send("❌ Nie znaleziono produktu!")
        return
    old = product["price"]
    product["price"] = price
    await ctx.send(f"✅ **{product['name']}** — `{old:.2f}` ➜ `{price:.2f}` PLN")


@bot.command(name="refresh")
async def refresh_cmd(ctx):
    if ctx.author.id not in OWNER_IDS:
        await ctx.send("❌ Brak uprawnień!", delete_after=5)
        return
    ch = bot.get_channel(CHANNEL_ID)
    if ch:
        await ch.purge(limit=50, check=lambda m: m.author == bot.user)
        embeds = build_shop_embeds()
        await ch.send(embeds=embeds, view=ShopView())
        await ctx.send("✅ Sklep odświeżony!")
    else:
        await ctx.send("❌ Brak kanału!")


@bot.command(name="shophelp")
async def shophelp_cmd(ctx):
    if ctx.author.id not in OWNER_IDS:
        await ctx.send("❌ Brak uprawnień!", delete_after=5)
        return
    embed = discord.Embed(
        title="❖ Komendy admina",
        description=(
            "```ansi\n\u001b[1;31m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n```\n"
            "**📦 Zamówienia:**\n"
            "`!order KNS-1001` — szczegóły zamówienia\n"
            "`!orders` — lista zamówień\n"
            "`!findorders spotify_1m` — szukaj po produkcie\n"
            "`!findorders` — pokaż ID produktów\n"
            "`!setstatus KNS-1001 opłacone` — zmień status\n\n"
            "**🏪 Sklep:**\n"
            "`!stock` — stan magazynu\n"
            "`!addstock spotify_1m 10` — dodaj stock\n"
            "`!setprice spotify_1m 12.99` — zmień cenę\n"
            "`!refresh` — odśwież embed sklepu\n\n"
            "**📋 Statusy:**\n"
            "`oczekuje` 🟠 → `opłacone` 🟢 → `zrealizowane` ✅\n"
            "`anulowane` ⚫\n"
            "```ansi\n\u001b[1;31m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n```"
        ),
        color=MAIN_COLOR,
    )
    embed.set_author(name="❖ KNS Shop ❖", icon_url=LOGO_URL)
    embed.set_footer(text="❖ KNS Shop ❖", icon_url=LOGO_URL)
    await ctx.send(embed=embed)


# ══════════════════════════════════════
# EVENTY
# ══════════════════════════════════════
@bot.event
async def setup_hook():
    bot.add_view(ShopView())


@bot.event
async def on_ready():
    print(
        "\n\033[91m"
        "┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n"
        "┃                                   ┃\n"
        "┃       ❖  KNS SHOP BOT  ❖         ┃\n"
        "┃                                   ┃\n"
        "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛"
        "\033[0m"
    )
    print(f"  🔴 Bot: {bot.user}")
    print(f"  🔴 Serwery: {len(bot.guilds)}")
    print(f"  🔴 Produkty: {len(PRODUCTS)}")
    print(f"  🔴 Admini: {len(OWNER_IDS)}\n")

    ch = bot.get_channel(CHANNEL_ID)
    if ch:
        await ch.purge(limit=50, check=lambda m: m.author == bot.user)
        embeds = build_shop_embeds()
        await ch.send(embeds=embeds, view=ShopView())
        print(f"  🛍️ Sklep → #{ch.name}")
    else:
        print(f"  ❌ Brak kanału: {CHANNEL_ID}")


bot.run(DISCORD_TOKEN)