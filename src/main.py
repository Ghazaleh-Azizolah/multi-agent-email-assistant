import asyncio
import os

from dotenv import load_dotenv
from openai import AsyncOpenAI
from agents import Runner, set_default_openai_client, set_tracing_disabled

from ai_agents import (
    internship_manager_agent,
    email_manager_agent,
)


# Load environment variables
load_dotenv()


# Configure OpenAI compatible client
api_key = os.getenv("AVALAI_API_KEY")

client = AsyncOpenAI(
    base_url="https://api.avalai.ir/v1",
    api_key=api_key,
)

set_default_openai_client(client)
set_tracing_disabled(True)


async def main():

    emails = [
        """
سلام،
من دانشجوی مهندسی کامپیوتر هستم و علاقه‌مند به کارآموزی در حوزه هوش مصنوعی هستم.
اگر فرصت مناسبی وجود دارد، خوشحال می‌شوم رزومه خود را ارسال کنم.
با تشکر
""",
        """
سلام و احترام،
اینجانب دانشجوی مهندسی کامپیوتر هستم و تجربه پروژه‌ای در زمینه یادگیری ماشین و پردازش زبان طبیعی دارم.
مایلم برای موقعیت کارآموزی مهندسی هوش مصنوعی در شرکت شما درخواست بدهم.
با سپاس
""",
        """
سلام،
من دنبال کارآموزی هستم.
اگر نیرو خواستید بهم خبر بدید.
مرسی
"""
    ]

    prompt = (
        "از میان ایمیل‌های زیر فقط حرفه‌ای‌ترین ایمیل را انتخاب کن "
        "و فقط متن همان ایمیل را برگردان:\n\n"
    )

    for index, email in enumerate(emails, start=1):
        prompt += f"Email {index}:\n{email}\n\n"

    # Step 1: Select the best email
    selection_result = await Runner.run(
        internship_manager_agent,
        prompt
    )

    selected_email = selection_result.final_output

    print("\nSelected email:\n")
    print(selected_email)


    # Step 2: Format and send the email
    send_result = await Runner.run(
        email_manager_agent,
        selected_email
    )

    print("\nEmail manager result:\n")
    print(send_result.final_output)


if __name__ == "__main__":
    asyncio.run(main())