from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import requests, io, random

def get_victima(update):
    if update.message.reply_to_message:
        return update.message.reply_to_message.from_user.first_name
    partes = update.message.text.split()
    if len(partes) > 1:
        return partes[1]
    return "al aire"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hola! Soy Bellith! \n\n"
        "PELEA:\n/embarazar /pregnant /abofetear /morder /patada /cachete\n\n"
        "CARINO:\n/besar /abrazar\n\n"
        "DIVERSION:\n/ship /dado /chiste /piropo\n\n"
        "IA GRATIS:\n/preguntar quien es Eren?\n\n"
        "IMAGENES:\n/imagen gato con sombrero\n\n"
        "Escribe /help para ver todo"
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hola! Soy Bellith! \n\n"
        "COMO SE USA:\n"
        "Para usar un comando con alguien, responde a su mensaje y escribe el comando.\n"
        "Ejemplo: Responde a un mensaje de tu amiga y escribe /patada\n\n"
        "LISTA COMPLETA:\n"
        "/embarazar - Embaraza a alguien en el rol\n"
        "/pregnant - Lo mismo pero en ingles\n"
        "/abofetear - Da una bofetada\n"
        "/morder - Muerde a alguien\n"
        "/patada - Da una patadota\n"
        "/cachete - Da un cachetadon\n"
        "/besar - Besa a alguien\n"
        "/abrazar - Abraza a alguien\n"
        "/ship - Ve tu compatibilidad con alguien\n"
        "/dado - Tira un dado del 1 al 6\n"
        "/chiste - Cuenta un chiste\n"
        "/piropo - Le dice un piropo a alguien\n"
        "/preguntar - Preguntale algo a la IA. Ejemplo: /preguntar quien es Mikasa?\n"
        "/imagen - Genera una imagen. Ejemplo: /imagen gato con sombrero\n"
        "/start - Ver la presentacion\n"
        "/help - Ver esta lista"
    )

# PELEA
async def embarazar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    yo = update.message.from_user.first_name
    v = get_victima(update)
    await update.message.reply_text(f"!{yo} ha embarazado a {v} en el rol! A comprar panales en el rol!")

async def abofetear(update: Update, context: ContextTypes.DEFAULT_TYPE):
    yo = update.message.from_user.first_name
    v = get_victima(update)
    await update.message.reply_text(f"PAF! {yo} le dio una bofetada a {v}! Se escucho hasta en Britechester!")

async def morder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    yo = update.message.from_user.first_name
    v = get_victima(update)
    await update.message.reply_text(f"AUCH! {yo} mordio a {v}! Dejo marca y todo!")

async def patada(update: Update, context: ContextTypes.DEFAULT_TYPE):
    yo = update.message.from_user.first_name
    v = get_victima(update)
    await update.message.reply_text(f"PUM! {yo} le dio una patadota a {v} y lo mando a volar!")

async def cachete(update: Update, context: ContextTypes.DEFAULT_TYPE):
    yo = update.message.from_user.first_name
    v = get_victima(update)
    await update.message.reply_text(f"ZAS! {yo} le dio un cachetadon a {v}!")

# CARINO
async def besar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    yo = update.message.from_user.first_name
    v = get_victima(update)
    await update.message.reply_text(f"{yo} beso a {v}! Ay, que romantico!")

async def abrazar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    yo = update.message.from_user.first_name
    v = get_victima(update)
    await update.message.reply_text(f"{yo} abrazo a {v} bien fuerte! No lo suelta!")

# DIVERSION
async def ship(update: Update, context: ContextTypes.DEFAULT_TYPE):
    yo = update.message.from_user.first_name
    v = get_victima(update)
    por = random.randint(0, 100)
    await update.message.reply_text(f"{yo} x {v} tienen {por}% de compatibilidad! {'SON ALMAS GEMELAS!' if por>80 else 'Mmm... mejor de amigos'}")

async def dado(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Salio un {random.randint(1,6)}!")

async def chiste(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chistes = [
        "Que hace una abeja en el gimnasio? Zum-ba!",
        "Por que Eren no usa WhatsApp? Porque siempre esta en modo Titan!",
        "Que le dice un Sim a otro? No me quites el inodoro, que estoy inspirado!"
    ]
    await update.message.reply_text(random.choice(chistes))

async def piropo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    v = get_victima(update)
    await update.message.reply_text(f"{v}, eres mas bonito que un Sim con todo en verde!")

# IA GRATIS - RESPONDE PREGUNTAS
async def preguntar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Escribe: /preguntar quien es Mikasa?")
        return
    pregunta = " ".join(context.args)
    await update.message.reply_text("Pensando... ")
    try:
        url = f"https://text.pollinations.ai/{pregunta}?model=openai"
        r = requests.get(url, timeout=30)
        texto = r.text[:1000]
        await update.message.reply_text(texto)
    except:
        await update.message.reply_text("Ay, la IA se durmio, intenta de nuevo")

async def imagen(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Escribe: /imagen gato con sombrero")
        return
    prompt = " ".join(context.args)
    await update.message.reply_text(f"Generando imagen de: {prompt}... espera")
    url = f"https://image.pollinations.ai/prompt/{prompt}"
    try:
        r = requests.get(url, timeout=30)
        await update.message.reply_photo(photo=io.BytesIO(r.content), caption=f"Imagen de: {prompt}")
    except:
        await update.message.reply_text("Ay, fallo la imagen, intenta de nuevo")

TOKEN = "PEGA AQUI TU TOKEN NUEVO"

app = Application.builder().token(TOKEN).build()
for cmd, func in [
    ("start", start), ("help", help_cmd),
    ("embarazar", embarazar), ("pregnant", embarazar),
    ("abofetear", abofetear), ("morder", morder), ("patada", patada),
    ("cachete", cachete), ("besar", besar), ("abrazar", abrazar),
    ("ship", ship), ("dado", dado), ("chiste", chiste),
    ("piropo", piropo), ("preguntar", preguntar), ("imagen", imagen),
]:
    app.add_handler(CommandHandler(cmd, func))
app.run_polling()
