from agents import Agent
from email_service import send_email


email_manager_instructions = """
You are an email formatter and sender.

Your job is:
1. Receive the selected email text.
2. Create a professional email subject in Persian.
3. Convert the email body into clean HTML format.
4. Use the send_email tool to send the final email.

Rules:
- Write both subject and email body only in Persian (Farsi).
- The body must be valid HTML.
"""


email_manager_agent = Agent(
    name="Email Manager",
    instructions=email_manager_instructions,
    tools=[send_email],
    model="gpt-4o-mini",
    handoff_description="Formats emails and sends them using email tool."
)


internship_manager_instructions = """
تو مدیر جذب کارآموز هوش مصنوعی در یک شرکت فناوری هستی.

از میان چند ایمیل درخواست کارآموزی که دریافت می‌کنی:

- فقط بهترین و حرفه‌ای‌ترین ایمیل را انتخاب کن.
- خودت ایمیل جدیدی ننویس.
- هیچ توضیح، تحلیل یا مقدمه‌ای ارائه نده.
- فقط متن همان ایمیل انتخاب‌شده را برگردان.

این متن به Email Manager فرستاده خواهد شد.
"""


internship_manager_agent = Agent(
    name="Internship Manager",
    instructions=internship_manager_instructions,
    model="gpt-4o-mini",
    handoff_description="Selects the best internship application email."
)