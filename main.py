import discord
from discord import app_commands
from discord.ext import commands
import random
import os

class MyBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        super().__init__(command_prefix="!", intents=intents)
    async def setup_hook(self):
        await self.tree.sync()
        print(f"슬래시 명령어 동기화 완료!")

bot = MyBot()
user_data = {}
vending_machine = {}

# 자판기 및 도박 명령어 (이전과 동일)
@bot.tree.command(name="잔액", description="내 현재 잔액 확인")
async def wallet(interaction: discord.Interaction):
    money = user_data.get(interaction.user.id, 0)
    await interaction.response.send_message(f"💰 잔액: `{money:,}원`", ephemeral=True)

@bot.tree.command(name="상품추가", description="[관리자] 상품 추가")
async def add_item(interaction: discord.Interaction, 상품명: str, 가격: int):
    if not interaction.user.guild_permissions.administrator:
        return await interaction.response.send_message("관리자 전용입니다.", ephemeral=True)
    vending_machine[상품명] = 가격
    await interaction.response.send_message(f"✅ 추가 완료: {상품명}")

# [핵심] 맨 마지막 줄 - 이대로 넣으세요!
bot.run(os.getenv('BOT_TOKEN'))

