from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes
from storage import data, save

keyboard = [
    ["➕ افزودن کار", "🗂 لیست کارها"],
    ["❌ حذف کار"]
]

markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

ADD = "ADD"
DELETE = "DELETE"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text("ربات حرفه‌ای فعال شد 👌", reply_markup=markup)

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    mode = context.user_data.get("mode")

    # افزودن
    if text == "➕ افزودن کار":
        context.user_data["mode"] = ADD
        await update.message.reply_text("کار جدید رو بنویس ✍️")
        return

    if mode == ADD:
        data["tasks"].append(text)
        save(data)
        context.user_data.clear()
        await update.message.reply_text("✔️ ذخیره شد")
        return

    # لیست
    if text == "🗂 لیست کارها":
        if not data["tasks"]:
            await update.message.reply_text("خالیه ❌")
            return

        msg = "\n".join([f"{i+1}- {t}" for i, t in enumerate(data["tasks"])])
        await update.message.reply_text(msg)
        return

    # حذف
    if text == "❌ حذف کار":
        if not data["tasks"]:
            await update.message.reply_text("چیزی نیست ❌")
            return

        msg = "\n".join([f"{i+1}- {t}" for i, t in enumerate(data["tasks"])])
        context.user_data["mode"] = DELETE
        await update.message.reply_text("شماره رو بفرست:\n\n" + msg)
        return

    if mode == DELETE:
        if text.isdigit():
            i = int(text) - 1
            if 0 <= i < len(data["tasks"]):
                removed = data["tasks"].pop(i)
                save(data)
                await update.message.reply_text(f"❌ حذف شد: {removed}")
            else:
                await update.message.reply_text("اشتباه ❌")
        else:
            await update.message.reply_text("فقط عدد بفرست")

        context.user_data.clear()
        return

    await update.message.reply_text("از دکمه‌ها استفاده کن 👇")