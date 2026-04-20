

from telegram import Update
from telegram.ext import Application, MessageHandler, filters

async def echo(update: Update, context):
    print(update.message.text)
    await update.message.reply_text(update.message.text)

app = Application.builder().token("8591519404:AAF-pVhnmBy-2MKV21AGoWY1ggMxJKBAd5A").build()
app.add_handler(MessageHandler(filters.TEXT, echo))
app.run_polling()

#
#samarrathore482_db_user
#oK7uEAhTc5UdLDVE
#
#
#mongodb+srv://samarrathore482_db_user:oK7uEAhTc5UdLDVE@cluster0.cywtpp9.mongodb.net/