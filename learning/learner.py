from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from learning.feedback import save_experience


load_dotenv()


model = ChatOpenAI(
    model="gpt-5.4",
    temperature=0
)


def generate_lesson(
    question,
    answer,
    feedback
):

    prompt = f"""
You are a learning system for an AI Data Analyst.

The AI agent answered a user's question.

User question:
{question}

AI answer:
{answer}

User feedback:
{feedback}

Analyze the feedback and create a short lesson
that the AI agent can use to improve future answers.

Focus on:
- What was wrong?
- What should the agent do differently?
- When should it use this strategy?

Return only the lesson.
"""

    response = model.invoke(prompt)

    return response.content


def learn_from_feedback(
    question,
    sql_query,
    answer,
    feedback
):

    lesson = generate_lesson(
        question,
        answer,
        feedback
    )

    save_experience(
        question=question,
        sql_query=sql_query,
        answer=answer,
        feedback=feedback,
        lesson=lesson
    )

    return lesson