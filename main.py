
from agent.research_agent import ask_gemini

print("Research Agent Started!")

question = input("\nEnter your question: ")

print("\nResearching...\n")

answer = ask_gemini(question)

print("Gemini Response:\n")
print(answer)
