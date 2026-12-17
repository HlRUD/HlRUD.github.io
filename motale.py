
import logging
import asyncio
from splusthon import SoroushClient, events

logging.basicConfig(
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.WARNING
)

DATA_FILE = "data.json"
SESSION_FILE = "splus.session"

client = SoroushClient("splus")

tasks = {}

# سرعت‌ها
SPEEDS = {
    "کند": 1,
    "متوسط": 0.5,
    "سریع": 0.2
}

# انیمیشن جق
WORDS = [
"✊🏿=====>", "=✊🏿====>💦", "==✊🏿===>", "===✊🏿==>💦", "====✊🏿=>", "=====✊🏿>💦", "====✊🏿=>", "===✊🏿==>💦", "==✊🏿===>", "=✊🏿====>💦"
]

# انیمیشن سکس
STUDY_WORDS = ["من🍆🍑تو", "من🍆    () 🍑تو"]


@client.on(events.NewMessage(outgoing=True))
async def handler(event):

    text = (event.raw_text or "").strip()
    chat_id = event.chat_id

    # دستور توقف
    if text in ["توقف"]:
        task = tasks.get(chat_id)
        if task:
            task.cancel()
        return

    # تشخیص دستور و سرعت
    parts = text.split()

    if len(parts) < 2:
        return

    speed_name = parts[-1]
    command = " ".join(parts[:-1])

    if speed_name not in SPEEDS:
        return

    if command == "جق":
        selected = WORDS

    elif command == "سکس":
        selected = STUDY_WORDS

    else:
        return

    # توقف انیمیشن قبلی
    old_task = tasks.get(chat_id)

    if old_task:
        old_task.cancel()

    async def animate(words, delay):

        try:
            msg = await event.reply(words[0])
            index = 1

            while True:
                await asyncio.sleep(delay)
                await msg.edit(words[index])
                index = (index + 1) % len(words)

        except asyncio.CancelledError:
            pass

        except Exception as e:
            logging.error(f"Animation error: {e}")

        finally:
            if tasks.get(chat_id) is asyncio.current_task():
                tasks.pop(chat_id, None)

    tasks[chat_id] = asyncio.create_task(
        animate(selected, SPEEDS[speed_name])
    )


if __name__ == "__main__":
    print("Soroush Animation Started!")
    client.start()
    client.run_until_disconnected()
