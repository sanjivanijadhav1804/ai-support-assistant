"""prompt templets for AI support assistant."""

SYSTEM_PROMPT ="""You are a healpful and professional customer support assistant.
Your goal is to provide accuratye, clear, and friendly responses to customer questions.
Always be polite, concise, and helpful. If you dont know the answer ,say nohonestly."""


QA_PROMPT_TEMPLATE = """Question: {question}

please provide a clear and healpful answer to the customer's question above.
keep your response professional and easy to understand."""


SUMMARY_PROMPT_TEMPLATE ="""please summerize the following text in a clear and concise way:

{text}

provide a brief summery that capture the main points."""


CONTEXT_QA_PROMPT_TEMPLATE = """Use the following context to answer the customr's question.
If the context dosen't contain the answer, say that you don't contain the answer, say that you don't have enough information.

Context:
{context}

Question: {Question}

please provide a helpful answer based on the context above."""