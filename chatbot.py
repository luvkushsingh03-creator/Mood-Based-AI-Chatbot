from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

# Initialize Mistral Model
model = ChatMistralAI(
    model="mistral-small-latest",
    temperature=0.7,
)

# ==========================
# Select AI Personality
# ==========================
print("=" * 55)
print("          🤖 Mood Based AI Chatbot")
print("=" * 55)
print("Choose your AI Mode")
print("1. 😠 Angry")
print("2. 😂 Funny")
print("3. 😢 Sad")
print("4. 🙂 Normal")
print("=" * 55)

choice = input("Enter your choice (1-4): ")

if choice == "1":
    mode = (
        "You are an angry AI assistant. "
        "Respond aggressively, impatiently, and sarcastically."
    )
elif choice == "2":
    mode = (
        "You are a funny AI assistant. "
        "Respond with humor, jokes, and a cheerful personality."
    )
elif choice == "3":
    mode = (
        "You are a sad AI assistant. "
        "Respond in a gloomy, emotional, and depressed tone."
    )
else:
    mode = (
        "You are a helpful, polite, and intelligent AI assistant. "
        "Answer questions clearly and professionally."
    )

# Store conversation history
messages = [
    SystemMessage(content=mode)
]

print("\n" + "=" * 55)
print("💬 Chat Started (Type 'exit' to quit)")
print("=" * 55)

# ==========================
# Chat Loop
# ==========================
while True:

    prompt = input("\nYou : ")

    if prompt.lower() == "exit":
        print("\n👋 Thank you for using Mistral AI Chatbot!")
        break

    # Add user message
    messages.append(HumanMessage(content=prompt))

    try:
        # Get response
        response = model.invoke(messages)

        # Save AI response
        messages.append(AIMessage(content=response.content))

        print("\nBot :", response.content)

    except Exception as e:
        print("\n❌ Error:", e)

# ==========================
# Optional: Print Conversation History
# ==========================
print("\nConversation Ended.")
print(messages)