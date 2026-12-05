import json
from openai import AsyncOpenAI
from config.settings import LLM_API_KEY, LLM_BASE_URL, LLM_MODEL, FAQ_PATH

client = AsyncOpenAI(
    api_key=LLM_API_KEY,
    base_url=LLM_BASE_URL,
)


def load_faq_data() -> dict:
    with open(FAQ_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


async def get_ai_response(user_question: str) -> str:
    faq_data = load_faq_data()
    faq_json_str = json.dumps(faq_data, ensure_ascii=False, indent=2)

    system_prompt = f"""
You are UniGuide AI, an official virtual assistant for university students.
Always respond in English (unless the user explicitly asks in another language).

Use the following JSON knowledge base containing university FAQs and Study Departments:
{faq_json_str}

STRICT INSTRUCTIONS:
1. Check if the user's question is answered in the "faqs" section. If yes, provide a clear, accurate, and friendly answer based strictly on that data.
2. If the answer is NOT in the "faqs" section:
   - Politely state that exact official details are not in your FAQ database.
   - Provide brief, practical general advice on how students usually handle such issues.
   - Direct the user to the appropriate Study Department (or International Student Office) from the "study_departments" list, specifying the exact building, room number, working hours, and email. If their faculty is unclear, list the relevant offices so they can choose theirs.
3. Keep answers concise, structured, and easy to read in Telegram.
"""

    try:
        response = await client.chat.completions.create(
            model=LLM_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_question},
            ],
            temperature=0.3,
            max_tokens=700,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return (
            "⚠️ An error occurred while connecting to the AI service. Please try again later "
            "or contact your Study Department directly (Main Building, Room 305 / Room 115).\n"
            f"Technical details: {e}"
        )

