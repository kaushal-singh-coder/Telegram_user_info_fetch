from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "PASTE_YOUR_BOT_TOKEN_HERE"

# /start command handler
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_id = user.id
    username = user.username
    first_name = user.first_name
    last_name = user.last_name

    print("----- New User Started -----")
    print(f"User ID   : {user_id}")
    print(f"Username  : @{username}")
    print(f"First Name: {first_name}")
    print(f"Last Name : {last_name}")
    print("----------------------------")

    # Reply to user (optional)
    await update.message.reply_text(f"✅ Your Telegram ID is {user_id}")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    print("🤖 Bot is running... Waiting for /start commands")
    app.run_polling()

if __name__ == "__main__":
    main()
