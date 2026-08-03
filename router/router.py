"""
Tool Router

Uses Qwen to decide which tool should answer the question.
"""

import json

from llm.qwen import QwenLLM


class ToolRouter:

    def __init__(self):

        self.llm = QwenLLM()

    def route(self, question):

        prompt = f"""
You are an AI Tool Router.

Your job is NOT to answer the question.

Return ONLY valid JSON.

Available tools:

RAG
Use for:
- Physics concepts
- Questions related to uploaded documents

CHAT
Use for:
- Greetings
- General conversation
- Coding help
- Explanations
- Anything not requiring the document

CALCULATOR
Use for:
- Mathematical calculations
- Arithmetic
- Numeric expressions

Examples:

Question:
What is projectile motion?

Output:
{{"tool":"RAG","input":"What is projectile motion?"}}

Question:
Hi

Output:
{{"tool":"CHAT","input":"Hi"}}

Question:
What is (45+9)*8 ?

Output:
{{"tool":"CALCULATOR","input":"(45+9)*8"}}

Now route this question.

Question:
{question}
"""

        response = self.llm.ask(prompt)

        try:
            return json.loads(response)

        except Exception:

            return {
                "tool": "CHAT",
                "input": question
            }