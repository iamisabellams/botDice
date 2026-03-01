import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
import random

load_dotenv()

# permite ler mensagens
intents = discord.Intents.default()
intents.message_content = True

# cria o bot com prefixo !
bot = commands.Bot(command_prefix="!", intents=intents)

# quando o bot conecta
@bot.event
async def on_ready():
    print(f"Bot online como {bot.user}")

# comando: !roll
@bot.command()
async def roll(ctx, texto):

    # divide no "d"
    partes = texto.split("d")

    # quantidade de dados
    quantidade = int(partes[0])

    # parte depois do "d"
    resto = partes[1]

    # verifica se tem + ou -
    if "+" in resto:
        lados, modificador = resto.split("+")
        modificador = int(modificador)

    elif "-" in resto:
        lados, modificador = resto.split("-")
        modificador = -int(modificador)

    else:
        lados = resto
        modificador = 0

    lados = int(lados)

    # rola os dados
    resultados = []

    for i in range(quantidade):
        numero = random.randint(1, lados)
        resultados.append(numero)

    # se for apenas 1 dado
    if quantidade == 1:
        total = resultados[0] + modificador

        await ctx.send(
            f"🎲 Rolagem: {texto}\n"
            f"Dado: {resultados[0]}\n"
            f"Total: {total}"
        )

    # se for mais de 1 dado
    else:
        maior = max(resultados)
        total = maior + modificador

        await ctx.send(
            f"🎲 Rolagem: {texto}\n"
            f"Dados: {resultados}\n"
            f"Maior dado: {maior}\n"
            f"Total (maior + mod): {total}"
        )

# inicia o bot
bot.run(os.getenv("TOKEN"))