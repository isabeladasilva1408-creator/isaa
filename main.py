import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

import os
TOKEN = os.getenv("TOKEN")


# ===== MENU PRINCIPAL =====
async def menu_principal(query):

    keyboard = [
        [InlineKeyboardButton("💎 GRUPO VIP", callback_data="vip"),
         InlineKeyboardButton("📦 PACKS", callback_data="packs")],

        [InlineKeyboardButton("📞 CHAMADA DE VÍDEO", callback_data="call"),
         InlineKeyboardButton("💬 NEGOCIAR CONTEÚDO", callback_data="negociar")],

        [InlineKeyboardButton("👤 PERFIL", callback_data="perfil"),
         InlineKeyboardButton("🔥 PRÉVIAS", url="https://t.me/isabela18y")]
    ]

    texto = """oiii amorzinho... 💖😈

já entrou aqui curioso né? 👀

escolhe aí embaixo e vem descobrir 😏👇
"""

    await query.edit_message_text(texto, reply_markup=InlineKeyboardMarkup(keyboard))


# ===== START COM VIDEO =====
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    # vídeo
    try:
        with open("video.mp4", "rb") as video:
            await update.message.reply_video(video)
    except:
        pass  # evita erro se não achar o vídeo

    keyboard = [
        [InlineKeyboardButton("💎 GRUPO VIP", callback_data="vip"),
         InlineKeyboardButton("📦 PACKS", callback_data="packs")],

        [InlineKeyboardButton("📞 CHAMADA DE VÍDEO", callback_data="call"),
         InlineKeyboardButton("💬 NEGOCIAR CONTEÚDO", callback_data="negociar")],

        [InlineKeyboardButton("👤 PERFIL", callback_data="perfil"),
         InlineKeyboardButton("🔥 PRÉVIAS", url="https://t.me/isabela18y")]
    ]

    texto = """oiii amorzinho... 💖😈

já entrou aqui curioso né? 👀

no meu VIP você vai encontrar coisas que eu não posto em lugar nenhum... 🔞🔥

💋 conteúdos sem censura
🔥 vídeos completos
👀 coisas exclusivas só pra quem paga

📦 packs especiais
📞 chamada ao vivo
💬 negociar conteúdo disponível

escolhe aí embaixo 😏👇
"""

    await update.message.reply_text(texto, reply_markup=InlineKeyboardMarkup(keyboard))


# ===== BOTÕES =====
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    # ===== VOLTAR =====
    if query.data == "menu":
        await menu_principal(query)

    # ===== VIP =====
    elif query.data == "vip":
        keyboard = [
            [InlineKeyboardButton("⚡ 1 DIA — R$ 6,25", callback_data="vip_1")],
            [InlineKeyboardButton("🔥 7 DIAS — R$ 9,90", callback_data="vip_7")],
            [InlineKeyboardButton("💎 1 MÊS — R$ 16,90", callback_data="vip_30")],
            [InlineKeyboardButton("👑 PERMANENTE — R$ 23,90", callback_data="vip_perm")],
            [InlineKeyboardButton("🔙 VOLTAR", callback_data="menu")]
        ]
        await query.edit_message_text("GRUPO VIP 💎\n\nESCOLHA SEU PLANO 👇", reply_markup=InlineKeyboardMarkup(keyboard))

    # ===== PACKS =====
    elif query.data == "packs":
        keyboard = [
            [InlineKeyboardButton("📦 BÁSICO — R$ 10,60", callback_data="pack_10")],
            [InlineKeyboardButton("🔥 PREMIUM — R$ 15,60", callback_data="pack_15")],
            [InlineKeyboardButton("💎 COMPLETO — R$ 21,60", callback_data="pack_21")],
            [InlineKeyboardButton("👑 ULTRA — R$ 32,60", callback_data="pack_32")],
            [InlineKeyboardButton("🔙 VOLTAR", callback_data="menu")]
        ]
        await query.edit_message_text("ESCOLHA SEU PACK 👇", reply_markup=InlineKeyboardMarkup(keyboard))

    # ===== CHAMADA =====
    elif query.data == "call":
        keyboard = [
            [InlineKeyboardButton("⚡ 5 MIN — R$ 10,60", callback_data="call_5")],
            [InlineKeyboardButton("🔥 10 MIN — R$ 16,60", callback_data="call_10")],
            [InlineKeyboardButton("💎 20 MIN — R$ 25,90", callback_data="call_20")],
            [InlineKeyboardButton("👑 30 MIN — R$ 39,90", callback_data="call_30")],
            [InlineKeyboardButton("🔙 VOLTAR", callback_data="menu")]
        ]
        await query.edit_message_text("ESCOLHA O TEMPO 👇", reply_markup=InlineKeyboardMarkup(keyboard))

    # ===== NEGOCIAR =====
    elif query.data == "negociar":
        keyboard = [
            [InlineKeyboardButton("💳 PAGAR / GERAR PIX", url="https://livepix.gg/isaa1")],
            [InlineKeyboardButton("📩 ENVIAR COMPROVANTE", url="https://t.me/eabelaa")],
            [InlineKeyboardButton("🔙 VOLTAR", callback_data="menu")]
        ]

        texto = """NEGOCIAR CONTEÚDO 💬

VALOR MÍNIMO: R$ 4,00

PAGUE O QUE PUDER E ENVIE O COMPROVANTE 👇
"""

        await query.edit_message_text(texto, reply_markup=InlineKeyboardMarkup(keyboard))

    # ===== PERFIL =====
    elif query.data == "perfil":
        texto = """👤 PERFIL

💋 NOME: Isabela
📲 USER: @eabelaa
🔞 18 ANINHOS
🔥 GOSTOSA SEM RESSENTIMENTOS

❓ QUALQUER DÚVIDA:
👉 https://t.me/eabelaa 💬
"""

        keyboard = [[InlineKeyboardButton("🔙 VOLTAR", callback_data="menu")]]

        await query.edit_message_text(texto, reply_markup=InlineKeyboardMarkup(keyboard))

    # ===== PAGAMENTO =====
    elif query.data.startswith(("vip_", "pack_", "call_")):

        valores = {
            "vip_1": "R$ 6,25",
            "vip_7": "R$ 9,90",
            "vip_30": "R$ 16,90",
            "vip_perm": "R$ 23,90",

            "pack_10": "R$ 10,60",
            "pack_15": "R$ 15,60",
            "pack_21": "R$ 21,60",
            "pack_32": "R$ 32,60",

            "call_5": "R$ 10,60",
            "call_10": "R$ 16,60",
            "call_20": "R$ 25,90",
            "call_30": "R$ 39,90"
        }

        valor = valores.get(query.data, "R$ ?")

        # 🥇 PRIMEIRA MENSAGEM
        await query.message.reply_text(f"""💳 PAGAMENTO

VALOR: {valor}

💸 PAGAMENTO VIA PIX

📸 QR CODE DISPONÍVEL ACIMA
""")

        await asyncio.sleep(1.5)

        # 🥈 SEGUNDA MENSAGEM
        keyboard = [
            [InlineKeyboardButton("💳 PAGAR AGORA", url="https://livepix.gg/isaa1")],
            [InlineKeyboardButton("📩 ENVIAR COMPROVANTE", url="https://t.me/eabelaa")],
            [InlineKeyboardButton("💬 SUPORTE", url="https://t.me/eabelaa")]
        ]

        await query.message.reply_text(
            "⚠️ Após realizar o pagamento, envie o comprovante para liberação 👇",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )


# ===== RODAR =====
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))

print("Bot rodando...")
app.run_polling()

from flask import Flask
import threading

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot rodando!"

def run_bot():
    import asyncio
    asyncio.run(main())  # sua função principal do bot

if __name__ == "__main__":
    t = threading.Thread(target=run_bot)
    t.start()
    app.run(host="0.0.0.0", port=10000)