from studybuddy.llm import get_llm

question = "Explain an LLM in one sentence."

for temp in [0, 1]:
    print("\nTemperature:", temp)

    llm = get_llm(temperature=temp)

    response = llm.invoke([
        ("system", "You are a helpful AI teacher."),
        ("human", question)
    ])

    print("ANSWER:", response.content)
