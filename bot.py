import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# Get token from Railway Environment Variables
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHANNEL_URL = os.getenv("CHANNEL_URL", "https://t.me/your_channel_here")
SUPPORT_URL = os.getenv("SUPPORT_URL", "https://t.me/your_support_here")


def get_main_menu():
    keyboard = [
        [
            InlineKeyboardButton("🎰 Slots & Games", callback_data="slots"),
            InlineKeyboardButton("🃏 Live Tables", callback_data="live"),
        ],
        [
            InlineKeyboardButton("⚽ Sports Updates", callback_data="sports"),
            InlineKeyboardButton("🎁 Daily Events", callback_data="events"),
        ],
        [
            InlineKeyboardButton("📢 Official Channel", url=CHANNEL_URL),
            InlineKeyboardButton("💬 24/7 Support", url=SUPPORT_URL),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send welcome message with inline keyboard."""
    user = update.effective_user
    welcome_text = (
        f"សួស្តី {user.first_name}! 🏆\n\n"
        "សូមស្វាគមន៍មកកាន់ **SB24** សេវាកម្ម 24h ទំនុកចិត្តនិងសុវត្តិភាព 100%✅\n\n"
        "សូមជ្រើសរើសមុខងារខាងក្រោមដើម្បីស្វែងរកព័ត៌មាន និងសេវាកម្ម៖"
    )
    await update.message.reply_text(
        welcome_text, parse_mode="Markdown", reply_markup=get_main_menu()
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a help message."""
    text = (
        "📌 **ជំនួយ (Help Center)**\n\n"
        "/start - បើកម៉ឺនុយដើម (Main Menu)\n"
        "/games - មើលបញ្ជីហ្គេម និងកម្សាន្ត\n"
        "/support - ទាក់ទងផ្នែកបម្រើសេវាកម្ម 24/7"
    )
    await update.message.reply_text(text, parse_mode="Markdown")


async def games_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send game categories."""
    await update.message.reply_text(
        "🎮 សូមជ្រើសរើសប្រភេទកម្សាន្តដែលអ្នកចូលចិត្ត៖",
        reply_markup=get_main_menu(),
    )


async def support_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send support contact."""
    keyboard = [[InlineKeyboardButton("💬 ទាក់ទង Admin 24/7", url=SUPPORT_URL)]]
    await update.message.reply_text(
        "ក្រុមការងារ SB24 រង់ចាំជួយអ្នក 24 ម៉ោងលើ 24 ម៉ោង! ✅",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle inline button presses."""
    query = update.callback_query
    await query.answer()

    back_button = [[InlineKeyboardButton("🔙 ត្រឡប់ក្រោយ (Back)", callback_data="back")]]

    if query.data == "slots":
        text = "🎰 **Slots & Games**\n\nស្វែងយល់ពីហ្គេមកម្សាន្តថ្មីៗ និងការអាប់ដេតប្រចាំថ្ងៃ។\n\nទាក់ទង Admin ដើម្បីទទួលបានព័ត៌មានលម្អិត!"
    elif query.data == "live":
        text = "🃏 **Live Tables**\n\nបទពិសោធន៍ផ្សាយផ្ទាល់កម្រិត HD 24/7 ជាមួយសុវត្ថិភាពខ្ពស់។"
    elif query.data == "sports":
        text = "⚽ **Sports Updates**\n\nតាមដានតារាងប្រកួត លទ្ធផល និងព័ត៌មានកីឡាជុំវិញពិភពលោក។"
    elif query.data == "events":
        text = "🎁 **Daily Events**\n\nចូលរួមសកម្មភាពប្រចាំថ្ងៃ និងទទួលបានព័ត៌មានពិសេសៗសម្រាប់សមាជិក។"
    elif query.data == "back":
        await query.edit_message_text(
            "🏆 **SB24** - សូមជ្រើសរើសមុខងារខាងក្រោម៖",
            parse_mode="Markdown",
            reply_markup=get_main_menu(),
        )
        return
    else:
        text = "សូមជ្រើសរើសមុខងារពីម៉ឺនុយដើម។"

    await query.edit_message_text(
        text, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup(back_button)
    )


def main() -> None:
    """Start the bot."""
    if not TOKEN:
        raise ValueError("No TELEGRAM_BOT_TOKEN set in environment variables!")

    application = Application.builder().token(TOKEN).build()

    # Command Handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("games", games_command))
    application.add_handler(CommandHandler("support", support_command))

    # Callback Handler
    application.add_handler(CallbackQueryHandler(button_handler))

    # Run the bot
    print("SB24 Bot is running...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
