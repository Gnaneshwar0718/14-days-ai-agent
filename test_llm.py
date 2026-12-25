from studybuddy.llm import get_llm

llm = get_llm()

reply = llm.invoke([
    ("system", "You are a patient teacher."),
    ("human", "Explain what an LLM is in 3 short lines.")
])

print(reply.content)
