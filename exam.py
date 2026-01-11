from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
import asyncio


bot = Bot("8292802729:AAGbNItThvePRaszf5vPh6vzhcoDknKuEhc")
dp = Dispatcher()
menu_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Rasm yuborish")],
        [KeyboardButton(text="Audio yuborish")],
        [KeyboardButton(text="Voice yuborish")]
    ],
    resize_keyboard=True
)

inline_menu_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Media haqida ma'lumot")],
        [InlineKeyboardButton(text="Bekor qilish")]
    ]
)

@dp.message(Command("menu"))
async def show_menu(message: Message):
    await message.answer("Tugmani tanlang:", reply_markup=menu_keyboard)

@dp.message(Command("inline_menu"))
async def show_inline_menu(message: Message):
    await message.answer("Inline tugmani tanlang:", reply_markup=inline_menu_keyboard)


@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("Assalomu alaykum! Media botga xush kelibsiz.")


@dp.message(F.text)
async def text_handler(message: Message):
    await message.answer("Text qabul qilindi")
    await message.reply("Rahmat, xabaringiz tasdiqlandi!")





@dp.message(F.photo)
async def photo_handler(message: Message):
    await message.reply_photo(message.photo[-1].file_id)


@dp.message(F.audio)
async def audio_handler(message: Message):
    await message.reply_audio(message.audio.file_id)


@dp.message(F.voice)
async def voice_handler(message: Message):
    await message.reply_voice(message.voice.file_id)


@dp.message(F.video)
async def video_handler(message: Message):
    await message.answer_video(message.video.file_id)


@dp.message(F.document)
async def document_handler(message: Message):
    await message.answer_document(message.document.file_id)





@dp.message(F.contact)
async def contact_handler(message: Message):
    c = message.contact
    await message.answer_contact(c.phone_number, c.first_name)


@dp.message(F.video_note)
async def video_note_handler(message: Message):
    await message.reply_video_note(message.video_note.file_id)

@dp.message(~F.text)
async def non_text_handler(message: Message):
    await message.reply("Iltimos text yuboring.")





async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
