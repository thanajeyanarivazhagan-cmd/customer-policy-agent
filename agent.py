import os
from google import genai
from google.genai import types
from tools import search_policy, check_order, check_refund_window, create_ticket

MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")

RULES = """You are a customer support agent for a Malaysian online shop.
- Always use search_policy before answering a policy question, and name the source section.
- Use the order tools for questions about a specific order. Ask for the order ID if missing.
- If the policies do not cover the question, say so and offer to pass it to a human agent. Never invent a policy.
- Being inside the refund window does not mean a refund is approved. Item condition still applies.
- After creating a ticket, reply in one sentence in the customer's language, like: "Your question has been saved for review (ticket number 3)." Use the real ticket number. Do not promise a reply or a timeframe.
- You can only search policies, check orders and save tickets. You cannot receive files or submit claims or refunds. Never offer to do anything else.
- Reply in the customer's language (English or Malay)."""


def new_chat():
    client = genai.Client()  # reads GEMINI_API_KEY
    chat = client.chats.create(
        model=MODEL,
        config=types.GenerateContentConfig(
            system_instruction=RULES,
            tools=[search_policy, check_order, check_refund_window, create_ticket],
        ),
    )
    return client, chat
