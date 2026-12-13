import telebot
import requests
from datetime import datetime
import random

BOT_TOKEN = "9062865948:AAE9L4r41Yg-Bj26XCppAlVayIGApB4bE7c"
OWNER_ID = 8489714123
API_URL = "https://info.killersharmabot.online/player-info?uid="
GROUP_LINK = "https://t.me/chetan_server"
PHOTO_URL = "https://i.ibb.co/39KQ0Qbq/image.jpg"

bot = telebot.TeleBot(BOT_TOKEN)

LOADING_MSGS = [
    "⏳ <b>Please wait...</b>\nFetching data ⚡",
    "🔍 <b>Searching...</b>\nHold on 🚀",
    "⚡ <b>Processing...</b>\nAlmost done 💎",
    "🎯 <b>Loading...</b>\nGetting info 📊",
    "🔄 <b>Please wait...</b>\nConnecting 🛡️"
]

def get_group_markup():
    markup = telebot.types.InlineKeyboardMarkup()
    markup.add(telebot.types.InlineKeyboardButton("➕ Add Me To Your Group", url=f"https://t.me/{bot.get_me().username}?startgroup=true"))
    return markup

def get_api_data(uid):
    try:
        response = requests.get(f"{API_URL}{uid}", timeout=10)
        return response.json() if response.status_code == 200 else None
    except:
        return None

def format_info(data):
    basic = data.get('basicInfo', {})
    guild = data.get('clanBasicInfo', {})
    pet = data.get('petInfo', {})
    social = data.get('socialInfo', {})
    ep_history = data.get('historyEpInfo', [])
    create_date = datetime.fromtimestamp(int(basic.get('createAt', 0))).strftime('%d-%m-%Y') if basic.get('createAt') else "N/A"
    last_login = datetime.fromtimestamp(int(basic.get('lastLoginAt', 0))).strftime('%d-%m-%Y %H:%M') if basic.get('lastLoginAt') else "N/A"
    last_bp = ep_history[0].get('eventName', 'N/A') if ep_history else "N/A"
    last_bp = last_bp.replace('T_53_SH_BP96_NAME', 'Season 96').replace('T_', 'S').replace('_NAME', '')
    return f"""ACCOUNT INFO
┣ 🏷️ Name ➜ {basic.get("nickname","N/A")}
┣ 🆔 UID ➜ {basic.get("accountId","N/A")}
┣ 🌍 Region ➜ {basic.get("region","N/A")}
┣ 🎮 Level ➜ {basic.get("level","N/A")}
┣ 🧪 EXP ➜ {basic.get("exp","N/A")}
┣ ❤️ Likes ➜ {basic.get("liked","N/A")}
┣ 📅 Created ➜ {create_date}
┣ 🕐 Last Login ➜ {last_login}
┗ 👑 Title ID ➜ {basic.get("title","N/A")}

🏆 RANK INFO
┣ 🎖️ BR Rank ➜ {basic.get("rank","N/A")} | Points: {basic.get("rankingPoints","N/A")}
┣ 🥇 Max BR Rank ➜ {basic.get("maxRank","N/A")}
┣ 🏅 CS Rank ➜ {basic.get("csRank","N/A")} | Points: {basic.get("csRankingPoints","N/A")}
┗ 🥈 Max CS Rank ➜ {basic.get("csMaxRank","N/A")}

🏰 GUILD INFO
┣ 🏷️ Name ➜ {guild.get("clanName","No Guild")}
┣ 👑 Leader ID ➜ {guild.get("captainId","N/A")}
┣ 👥 Members ➜ {guild.get("memberNum","0")}/{guild.get("capacity","0")}
┗ 🔢 Level ➜ {guild.get("clanLevel","N/A")}

🐾 PET INFO
┣ 🆔 Pet ID ➜ {pet.get("id","N/A")}
┣ 🎚️ Level ➜ {pet.get("level","N/A")}
┣ 🎨 Skin ID ➜ {pet.get("skinId","N/A")}
┗ 🧬 Skill ID ➜ {pet.get("selectedSkillId","N/A")}

🎫 ELITE PASS
┗ 🏅 Latest BP ➜ {last_bp}

🌐 SOCIAL INFO
┣ 🌍 Language ➜ {social.get("language","N/A")}
┣ 📊 Rank Show ➜ {social.get("rankShow","N/A")}
┗ 📝 Signature ➜ {social.get("signature","N/A")}

━━━━━━━━━━━━━━━━━━
⚡ POWERED BY @chetan"""

def format_level(data):
    basic = data.get('basicInfo', {})
    return f"""🎮 LEVEL INFO
┣ 🏷️ Name ➜ {basic.get("nickname","N/A")}
┣ 🆔 UID ➜ {basic.get("accountId","N/A")}
┣ 🎚️ Level ➜ {basic.get("level","N/A")}
┣ 🧪 EXP ➜ {basic.get("exp","N/A")}
┣ 💎 Prime Level ➜ {basic.get("primeLevel",{}).get("level","N/A")}
┗ 📊 Next Level ➜ {basic.get("level",0) + 1}

━━━━━━━━━━━━━━━━━━
⚡ POWERED BY @CHETANX_010"""

def format_guild(data):
    guild = data.get('clanBasicInfo', {})
    basic = data.get('basicInfo', {})
    return f"""🏰 GUILD INFO
┣ 🆔 Player UID ➜ {basic.get("accountId","N/A")}
┣ 🏷️ Guild Name ➜ {guild.get("clanName","No Guild")}
┣ 🆔 Clan ID ➜ {guild.get("clanId","N/A")}
┣ 👑 Owner ID ➜ {guild.get("captainId","N/A")}
┣ 🔢 Guild Level ➜ {guild.get("clanLevel","N/A")}
┣ 👥 Members ➜ {guild.get("memberNum","0")}/{guild.get("capacity","0")}
┗ 🧪 Player EXP ➜ {basic.get("exp","N/A")}

━━━━━━━━━━━━━━━━━━
⚡ POWERED BY @ZEERYxFF"""

def format_region(data):
    basic = data.get('basicInfo', {})
    return f"""🌍 REGION INFO
┣ 🏷️ Name ➜ {basic.get("nickname","N/A")}
┣ 🆔 UID ➜ {basic.get("accountId","N/A")}
┣ 🗺️ Region ➜ {basic.get("region","N/A")}
┣ 🌐 Language ➜ {basic.get("language","N/A")}
┗ 📱 Server ➜ {basic.get("server","N/A")}

━━━━━━━━━━━━━━━━━━
⚡ POWERED BY @ZEERYxFF"""

@bot.message_handler(commands=['start'])
def start_cmd(message):
    welcome_text = f"""
🎮 <b>Welcome {message.from_user.first_name}</b>

⚡ <b>Premium FF Tools</b>

🔥 Full Player Profile
⚡ Level & EXP Stats
🏰 Guild Information
🌍 Region Details

━━━━━━━━━━━━━━━━━━━━━━
📋 <b>COMMAND:</b> <code>/help</code>

🟢 <b>ONLINE 24/7</b>
⚡ <b>INSTANT RESULTS</b>
💎 <b>100% FREE</b>
"""
    markup = telebot.types.InlineKeyboardMarkup()
    markup.add(telebot.types.InlineKeyboardButton("➕ Add To Group", url=f"https://t.me/{bot.get_me().username}?startgroup=true"))
    markup.add(telebot.types.InlineKeyboardButton("💬 Official", url=GROUP_LINK))
    bot.send_photo(message.chat.id, PHOTO_URL, caption=welcome_text, parse_mode='HTML', reply_markup=markup)

# /help - Mobile Friendly Design
@bot.message_handler(commands=['help'])
@bot.message_handler(func=lambda m: m.text and m.text.lower() == 'help')
def help_cmd(message):
    help_text = """
💎 <b>PREMIUM COMMANDS</b> 💎

🔥 <b>/info</b> <code>UID</code>
   ➜ Full Player Profile

⚡ <b>/level</b> <code>UID</code>
   ➜ Level & EXP Stats

🏰 <b>/guild</b> <code>UID</code>
   ➜ Guild Information

🌍 <b>/region</b> <code>UID</code>
   ➜ Region & Server

━━━━━━━━━━━━━━━━━━━━━━
📝 <b>Example:</b> <code>/info 4488962191</code>

⚡ <b>Ultra Fast</b> | 🛡️ <b>Secure</b>
💎 <b>Free Forever</b>
"""
    bot.reply_to(message, help_text, parse_mode='HTML', reply_markup=get_group_markup())

@bot.message_handler(commands=['info'])
def info_cmd(message):
    try:
        uid = message.text.split()[1]
        loading = bot.reply_to(message, random.choice(LOADING_MSGS), parse_mode='HTML')
        bot.send_chat_action(message.chat.id, 'typing')
        data = get_api_data(uid)
        bot.delete_message(message.chat.id, loading.message_id)
        if data and data.get('basicInfo'):
            bot.reply_to(message, format_info(data), reply_markup=get_group_markup())
        else:
            bot.reply_to(message, "❌ <b>Player Not Found</b>", parse_mode='HTML', reply_markup=get_group_markup())
    except IndexError:
        bot.reply_to(message, "⚠️ <b>Usage:</b> <code>/info 4488962191</code>", parse_mode='HTML', reply_markup=get_group_markup())
    except:
        try: bot.delete_message(message.chat.id, loading.message_id)
        except: pass
        bot.reply_to(message, "❌ <b>Error occurred</b>", parse_mode='HTML', reply_markup=get_group_markup())

@bot.message_handler(commands=['Level', 'level'])
def level_cmd(message):
    try:
        uid = message.text.split()[1]
        loading = bot.reply_to(message, random.choice(LOADING_MSGS), parse_mode='HTML')
        bot.send_chat_action(message.chat.id, 'typing')
        data = get_api_data(uid)
        bot.delete_message(message.chat.id, loading.message_id)
        if data and data.get('basicInfo'):
            bot.reply_to(message, format_level(data), reply_markup=get_group_markup())
        else:
            bot.reply_to(message, "❌ <b>Player Not Found</b>", parse_mode='HTML', reply_markup=get_group_markup())
    except IndexError:
        bot.reply_to(message, "⚠️ <b>Usage:</b> <code>/level 4488962191</code>", parse_mode='HTML', reply_markup=get_group_markup())
    except:
        try: bot.delete_message(message.chat.id, loading.message_id)
        except: pass
        bot.reply_to(message, "❌ <b>Error occurred</b>", parse_mode='HTML', reply_markup=get_group_markup())

@bot.message_handler(commands=['Guild', 'guild'])
def guild_cmd(message):
    try:
        uid = message.text.split()[1]
        loading = bot.reply_to(message, random.choice(LOADING_MSGS), parse_mode='HTML')
        bot.send_chat_action(message.chat.id, 'typing')
        data = get_api_data(uid)
        bot.delete_message(message.chat.id, loading.message_id)
        if data and data.get('basicInfo'):
            bot.reply_to(message, format_guild(data), reply_markup=get_group_markup())
        else:
            bot.reply_to(message, "❌ <b>Player Not Found</b>", parse_mode='HTML', reply_markup=get_group_markup())
    except IndexError:
        bot.reply_to(message, "⚠️ <b>Usage:</b> <code>/guild 4488962191</code>", parse_mode='HTML', reply_markup=get_group_markup())
    except:
        try: bot.delete_message(message.chat.id, loading.message_id)
        except: pass
        bot.reply_to(message, "❌ <b>Error occurred</b>", parse_mode='HTML', reply_markup=get_group_markup())

@bot.message_handler(commands=['Region', 'region'])
def region_cmd(message):
    try:
        uid = message.text.split()[1]
        loading = bot.reply_to(message, random.choice(LOADING_MSGS), parse_mode='HTML')
        bot.send_chat_action(message.chat.id, 'typing')
        data = get_api_data(uid)
        bot.delete_message(message.chat.id, loading.message_id)
        if data and data.get('basicInfo'):
            bot.reply_to(message, format_region(data), reply_markup=get_group_markup())
        else:
            bot.reply_to(message, "❌ <b>Player Not Found</b>", parse_mode='HTML', reply_markup=get_group_markup())
    except IndexError:
        bot.reply_to(message, "⚠️ <b>Usage:</b> <code>/region 4488962191</code>", parse_mode='HTML', reply_markup=get_group_markup())
    except:
        try: bot.delete_message(message.chat.id, loading.message_id)
        except: pass
        bot.reply_to(message, "❌ <b>Error occurred</b>", parse_mode='HTML', reply_markup=get_group_markup())

@bot.message_handler(commands=['setapi'])
def set_api(message):
    if message.from_user.id!= OWNER_ID: return
    try:
        global API_URL
        API_URL = message.text.split()[1]
        bot.reply_to(message, f"✅ <b>API Updated!</b>", parse_mode='HTML')
    except:
        bot.reply_to(message, "⚠️ <b>Use:</b> <code>/setapi https://new-api.com?uid=</code>", parse_mode='HTML')

@bot.message_handler(content_types=['new_chat_members'])
def welcome_group(message):
    for member in message.new_chat_members:
        if member.id == bot.get_me().id:
            group_text = """
🎉 <b>Bot Added!</b>

Use <code>/help</code> for commands ⚡
"""
            bot.send_photo(message.chat.id, PHOTO_URL, caption=group_text, parse_mode='HTML', reply_markup=get_group_markup())

print("Mobile Friendly Bot Started...")
bot.infinity_polling()
