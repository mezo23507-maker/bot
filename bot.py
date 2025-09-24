from telethon import TelegramClient, events
import re

# ضع هنا بيانات البوت الخاصة بك
api_id = 28734016
api_hash = 'cb56a0a52467f71332e73b97ec69141f'
bot_token = '8147363767:AAFNRUlS7SBQSMvI3p-gSVUYr-daNHspt2Y'

# تهيئة العميل
client = TelegramClient('bot_session', api_id, api_hash).start(bot_token=bot_token)

@client.on(events.NewMessage)
async def handler(event):
    msg = event.message.message

    # التأكد من وجود رابط Ludo في الرسالة
    if 'ludoclub.com' in msg.lower():
        # استخراج كل الأكواد بعد "Code:" أو "كود:"
        matches = re.findall(r'(?:Code|كود)\s*[:\-]?\s*([A-Z0-9]+)', msg, re.IGNORECASE)
        if matches:
            codes = ', '.join(f"`{c}`" for c in matches)
            await event.reply(f"الأكواد الموجودة في الرابط: {codes}")