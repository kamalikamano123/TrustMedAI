from .config import client, MODEL_NAME
from .prompt import SYSTEM_PROMPT   # or prompts if you renamed it


def generate_counterfactual(text, instruction):

    response = client.chat.completions.create(

        model=MODEL_NAME,

        temperature=0,

        messages=[

            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },

            {
                "role": "user",
                "content": f"""
Patient Note:

{text}

Instruction:

{instruction}
"""
            }

        ]

    )

    return response.choices[0].message.content.strip()