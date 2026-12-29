import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Get Bot Token from Railway Environment Variables
TOKEN = os.getenv("BOT_TOKEN")

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📢 Official Channel", url="https://t.me/YourChannelLink")],
        [InlineKeyboardButton("💬 24/7 Support", url="https://t.me/YourSupportUsername")],
        [InlineKeyboardButton("ℹ️ Information", callback_data="info")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    welcome_text = (
        "🏆 *សូមស្វាគមន៍មកកាន់ SB24*\n\n"
        "សេវាកម្ម 24h ទំនុកចិត្ត និងសុវត្តិភាព 100% ✅\n"
        "សូមជ្រើសរើសម៉ឺនុយខាងក្រោមដើម្បីទទួលបានព័ត៌មានបន្ថែម។"
    )
    await update.message.reply_text(welcome_text, parse_mode='Markdown', reply_markup=reply_markup)

# /help command
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        "📌 *ពាក្យបញ្ជាដែលអាចប្រើបាន:*\n"
        "/start - ចាប់ផ្តើមប្រើប្រាស់ Bot\n"
        "/support - ទាក់ទងផ្នែកបម្រើសេវាកម្ម 24/7\n"
        "/channel - ចូលទៅកាន់ Channel ផ្លូវការ"
    )
    await update.message.reply_text(help_text, parse_mode='Markdown')

# /support command
async def support(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💬 សម្រាប់ការសាកសួរព័ត៌មានបន្ថែម សូមទាក់ទងមកកាន់ Admin 24/7:\n👉 @YourSupportUsername"
    )

# /channel command
async def channel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📢 តាមដានព័ត៌មានថ្មីៗ និងការផ្តល់ជូនពិសេសនៅទីនេះ:\n👉 https://t.me/YourChannelLink"
    )

if __name__ == '__main__':
    if not TOKEN:
        raise ValueError("No BOT_TOKEN found! Please set it in your environment variables.")
    
    app = ApplicationBuilder().token(TOKEN).build()
    
    # Add Handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("support", support))
    app.add_handler(CommandHandler("channel", channel))
    
    print("Bot is running...")
    app.run_polling()
