import discord
from discord.ext import commands
import os
import random

intents = discord.Intents.default()
intents.message_content = True


bot = commands.Bot(command_prefix='/', intents=intents)

@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")


@bot.command()
async def saludar(ctx):
   await ctx.send(f"hola{ctx.author.name}! \n como estas?")

@bot.command() 
async def meme(ctx):
    img = os.listdir('img')
    img_random = random.choice(img)


    with open(f'img/{img_random}', 'rb')as f:
        imagen = discord.File(f)
    await ctx.send(file=imagen)

@bot.command()
async def despedir(ctx):
    await ctx.send(f"ADIOS A TODOS!!")

@bot.command()
async def meme17(ctx):
     with open(f'img/meme17.PNG', 'rb')as f:
        imagen = discord.File(f)
        await ctx.send(file=imagen)

@bot.command()
async def meme18(ctx):
     with open(f'img/meme18.png', 'rb')as f:
        imagen = discord.File(f)
        await ctx.send(file=imagen)

@bot.command()
async def meme19(ctx):
     with open(f'img/meme19.png', 'rb')as f:
        imagen = discord.File(f)
        await ctx.send(file=imagen)
bot.run(TOKEN)