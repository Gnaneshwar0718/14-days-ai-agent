from studybuddy.llm import get_llm

question = "Explain what an LLM is in simple words."

prompts = [
    "You are a patient teacher. Explain to beginners.",
    "You are a strict examiner. Explain formally and clearly.",
    "You are a friendly cricket fan. Explain using cricket examples."
]

llm = get_llm()

for prompt in prompts:
    print("\n" + "=" * 50)
    print("SYSTEM PROMPT:", prompt)

    response = llm.invoke([
        ("system", prompt),
        ("human", question)
    ])

    print("ANSWER:", response.content)