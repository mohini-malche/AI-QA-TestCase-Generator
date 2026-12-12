from ollama import chat
from prompts import TESTCASE_PROMPT

def generate_testcases(requirement):

    prompt = TESTCASE_PROMPT.format(
        requirement=requirement
    )

    response = chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]