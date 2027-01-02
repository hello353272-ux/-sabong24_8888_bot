import logging
import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# Environment Variables (Set these in Railway Variables)
BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
SUPPORT_URL = os.getenv("SUPPORT_URL", "https://t.me/YourAdminUsername")
WEBSITE_URL = os.getenv("WEBSITE_URL", "https://your-website.com")


def get_main_menu() -> InlineKeyboardMarkup:
  keyboard = [
      [
          InlineKeyboardButton("🎰 ហ្គេមស្លត់ (Slots)", callback_data="slots"),
          InlineKeyboardButton("🃏 កាស៊ីណូផ្ទាល់ (Live)", callback_data="live"),
      ],
      [
          InlineKeyboardButton("⚽ កីឡា (Sports)", callback_data="sports"),
          InlineKeyboardButton("🎁 ប្រូម៉ូសិន (Bonus)", callback_data="promo"),
      ],
      [
          InlineKeyboardButton("📝 ចុះឈ្មោះលេង (Register)", url=WEBSITE_URL),
          InlineKeyboardButton("💬 ទាក់ទង Admin 24h", url=SUPPORT_URL),
      ],
  ]
  return InlineKeyboardMarkup(keyboard)


def get_back_menu() -> InlineKeyboardMarkup:
  keyboard = [
      [InlineKeyboardButton("📝 ចុះឈ្មោះឥឡូវនេះ", url=WEBSITE_URL)],
      [InlineKeyboardButton("💬 ទាក់ទង Admin 24h", url=SUPPORT_URL)],
      [InlineKeyboardButton("⬅️ ត្រឡប់ក្រោយ", callback_data="main_menu")],
  ]
  return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
  welcome_text = (
      "🏆 <b>សូមស្វាគមន៍មកកាន់ SB24</b>\n\n"
      "សេវាកម្មរហ័សទាន់ចិត្ត 24 ម៉ោង ទំនុកចិត្ត និងសុវត្ថិភាព 100% ✅\n"
      "សូមជ្រើសរើសប្រភេទសេវាកម្មខាងក្រោម៖"
  )
  await update.message.reply_text(
      welcome_text,
      reply_markup=get_main_menu(),
      parse_mode="HTML",
  )


async def help_command(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
  text = (
      "ℹ️ <b>ជំនួយ (Help)</b>\n\n"
      "• /start - បើកម៉ឺនុយដើម\n"
      "• /games - មើលបញ្ជីហ្គេមទាំងអស់\n"
      "• /promo - មើលប្រូម៉ូសិនថ្មីៗ\n"
      "• /support - ទាក់ទងផ្នែកបម្រើសេវាកម្ម 24h"
  )
  await update.message.reply_text(
      text, reply_markup=get_main_menu(), parse_mode="HTML"
  )


async def games_command(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
  text = (
      "🎮 <b>ប្រភេទហ្គេមពេញនិយមនៅ SB24</b>\n\n"
      "• 🎰 ស្លត់ (JILI, PG Soft, Pragmatic)\n"
      "• 🃏 កាស៊ីណូផ្ទាល់ (Baccarat, Roulette, Sic Bo)\n"
      "• ⚽ កីឡា (បាល់ទាត់, ប្រដាល់, បាល់បោះ)\n"
      "• 🐟 បាញ់ត្រី (Fishing Games)"
  )
  await update.message.reply_text(
      text, reply_markup=get_main_menu(), parse_mode="HTML"
  )


async def promo_command(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
  text = (
      "🎁 <b>ប្រូម៉ូសិនពិសេស SB24</b>\n\n"
      "• សមាជិកថ្មីទទួលបានប្រាក់បន្ថែម 100%\n"
      "• ប្រាក់រង្វាន់ណែនាំមិត្តភក្តិប្រចាំថ្ងៃ\n"
      "• សងប្រាក់ចាញ់ប្រចាំសប្តាហ៍"
  )
  await update.message.reply_text(
      text, reply_markup=get_back_menu(), parse_mode="HTML"
  )


async def support_command(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
  text = (
      "💬 <b>ផ្នែកបម្រើសេវាកម្ម 24 ម៉ោង</b>\n\n"
      "ក្រុមការងារយើងខ្ញុំត្រៀមខ្លួនជួយដោះស្រាយគ្រប់បញ្ហារបស់លោកអ្នក។"
  )
  keyboard = [[InlineKeyboardButton("💬 ឆាតទៅកាន់ Admin", url=SUPPORT_URL)]]
  await update.message.reply_text(
      text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="HTML"
  )


async def button_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
  query = update.callback_query
  await query.answer()

  if query.data == "main_menu":
    await query.edit_message_text(
        "🏆 <b>សូមស្វាគមន៍មកកាន់ SB24</b>\n\n"
        "សូមជ្រើសរើសប្រភេទសេវាកម្មខាងក្រោម៖",
        reply_markup=get_main_menu(),
        parse_mode="HTML",
    )
  elif query.data == "slots":
    await query.edit_message_text(
        "🎰 <b>ហ្គេមស្លត់ (Slots)</b>\n\n"
        "ប្រមូលផ្តុំហ្គេមស្លត់ល្បីៗដូចជា PG Soft, JILI, Pragmatic Play ងាយស្រួលលេង និងងាយស្រួលឈ្នះ។",
        reply_markup=get_back_menu(),
        parse_mode="HTML",
    )
  elif query.data == "live":
    await query.edit_message_text(
        "🃏 <b>កាស៊ីណូផ្ទាល់ (Live Casino)</b>\n\n"
        "ផ្សាយផ្ទាល់កម្រិត HD 24 ម៉ោង៖ Baccarat, Roulette, Dragon Tiger, Sic Bo។",
        reply_markup=get_back_menu(),
        parse_mode="HTML",
    )
  elif query.data == "sports":
    await query.edit_message_text(
        "⚽ <b>ភ្នាល់កីឡា (Sports)</b>\n\n"
        "គ្របដណ្តប់គ្រប់ការប្រកួតបាល់ទាត់ និងកីឡាល្បីៗទូទាំងពិភពលោក ជាមួយហាងឆេងល្អបំផុត។",
        reply_markup=get_back_menu(),
        parse_mode="HTML",
    )
  elif query.data == "promo":
    await query.edit_message_text(
        "🎁 <b>ប្រូម៉ូសិនពិសេស SB24</b>\n\n"
        "• សមាជិកថ្មីទទួលបានប្រាក់បន្ថែម 100%\n"
        "• បង្វិលសងប្រចាំថ្ងៃ និងប្រចាំសប្តាហ៍\n"
        "• សេវាដាក់-ដកប្រាក់រហ័ស 24h",
        reply_markup=get_back_menu(),
        parse_mode="HTML",
    )


def main() -> None:
  app = ApplicationBuilder().token(BOT_TOKEN).build()

  app.add_handler(CommandHandler("start", start))
  app.add_handler(CommandHandler("help", help_command))
  app.add_handler(CommandHandler("games", games_command))
  app.add_handler(CommandHandler("promo", promo_command))
  app.add_handler(CommandHandler("support", support_command))
  app.add_handler(CallbackQueryHandler(button_handler))

  logger.info("SB24 Bot is running...")
  app.run_polling()


if __name__ == "__main__":
  main()
