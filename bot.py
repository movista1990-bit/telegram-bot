# -*- coding: utf-8 -*-
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# ================= إعدادات البوت =================
CONFIG = {
    'TOKEN': os.environ.get('BOT_TOKEN'),  # ⚠️ غير التوكن ده فوراً بعد التشغيل
    'CHANNEL_USERNAME': '@PANEL_FF999',
    'YOUTUBE_LINK': 'https://youtube.com/@pingplus999',
    'CONTENT_MESSAGE': 'Congrats! Your Link: https://swiftlnx.com/Panel'
}
# ================================================

async def is_subscribed(user_id, context):
    try:
        member = await context.bot.get_chat_member(
            chat_id=CONFIG['CHANNEL_USERNAME'], 
            user_id=user_id
        )
        if member.status in ['member', 'creator', 'administrator']:
            return True
    except Exception as e:
        print(f"Error checking subscription: {e}")
    return False

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    
    if await is_subscribed(user_id, context):
        await update.message.reply_text(CONFIG['CONTENT_MESSAGE'])
    else:
        keyboard = [
            [InlineKeyboardButton("اشترك في قناة التلجرام", url=f"https://t.me/{CONFIG['CHANNEL_USERNAME'].replace('@', '')}")],
            [InlineKeyboardButton("اشترك في قناة اليوتيوب", url=CONFIG['YOUTUBE_LINK'])],
            [InlineKeyboardButton("تم الاشتراك - تحقق", callback_data='check_sub')]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            "مرحباً بك!\nللاستمرار يرجى الاشتراك في القنوات ثم اضغط تحقق.",
            reply_markup=reply_markup
        )

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user_id = query.from_user.id
    
    if query.data == 'check_sub':
        if await is_subscribed(user_id, context):
            await query.edit_message_text(
                text="تم التحقق بنجاح!\n\n" + CONFIG['CONTENT_MESSAGE'],
                reply_markup=None
            )
        else:
            await query.edit_message_text(
                text="لم نكتشف اشتراكك بعد، تأكد من الضغط على Join في القناة.",
                reply_markup=query.message.reply_markup
            )

if __name__ == '__main__':
    print('جاري تشغيل البوت...')
    app = Application.builder().token(CONFIG['TOKEN']).build()
    
    app.add_handler(CommandHandler('start', start_command))
    app.add_handler(CallbackQueryHandler(button_click))
    
    app.run_polling()