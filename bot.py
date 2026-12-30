
            InlineKeyboardButton("🎰 Slots & Games", callback_data="slots"),
            InlineKeyboardButton("🃏 Live Tables", callback_data="live"),
        ],
        [
            InlineKeyboardButton("⚽ Sports Updates", callback_data="sports"),
            InlineKeyboardButton("🎁 Daily Events", callback_data="events"),
        ],
        [
            InlineKeyboardButton("📢 Channel", url=CHANNEL_URL),
            InlineKeyboardButton("💬 Support 24/7", url=SUPPORT_URL),
        ],
    ])


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message:
        return
    name = html.escape(update.effective_user.first_name or "User")
    text = (
        f"សួស្តី <b>{name}</b>! 🏆\n\n"
        "សូមស្វាគមន៍មកកាន់ <b>SB24 / Sabong24</b>។\n"
        "សូមជ្រើសរើសមុខងារខាងក្រោម៖"
    )
    await update.message.reply_text(text, parse_mode="HTML", reply_markup=main_menu())


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message:
        return
    await update.message.reply_text(
        "/start - ម៉ឺនុយដើម\n/games - ប្រភេទហ្គេម\n/support - ជំនួយ 24/7"
    )


async def games_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message:
        return
    await update.message.reply_text("🎮 ជ្រើសរើសប្រភេទកម្សាន្ត៖", reply_markup=main_menu())


async def support_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message:
        return
    kb = InlineKeyboardMarkup([[InlineKeyboardButton("💬 Support 24/7", url=SUPPORT_URL)]])
    await update.message.reply_text("សេវាកម្ម 24/7 ✅", reply_markup=kb)


async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if not query:
        return
    await query.answer()
    back = InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="back")]])

    messages = {
        "slots": "🎰 <b>Slots & Games</b>\nព័ត៌មានហ្គេម និងការអាប់ដេតប្រចាំថ្ងៃ។",
        "live": "🃏 <b>Live Tables</b>\nព័ត៌មានផ្សាយផ្ទាល់ 24/7។",
        "sports": "⚽ <b>Sports Updates</b>\nតារាងប្រកួត និងព័ត៌មានកីឡា។",
        "events": "🎁 <b>Daily Events</b>\nកម្មវិធីប្រចាំថ្ងៃសម្រាប់សមាជិក។",
    }
    if query.data == "back":
        await query.edit_message_text("🏆 ជ្រើសរើសមុខងារ៖", reply_markup=main_menu())
        return
    await query.edit_message_text(
        messages.get(query.data, "សូមជ្រើសរើសមុខងារ។"),
        parse_mode="HTML",
        reply_markup=back,
    )


def main() -> None:
    if not TOKEN:
        raise RuntimeError("Missing TELEGRAM_BOT_TOKEN")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("games", games_cmd))
    app.add_handler(CommandHandler("support", support_cmd))
    app.add_handler(CallbackQueryHandler(on_button))
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
