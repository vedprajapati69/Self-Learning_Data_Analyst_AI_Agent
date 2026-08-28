from dotenv import load_dotenv

from langchain_openai import ChatOpenAI

from agent.state import AgentState

from agent.prompts import SYSTEM_PROMPT

from agent.tools import execute_sql


load_dotenv()


model = ChatOpenAI(
    model="gpt-5.4",
    temperature=0
)


def generate_sql(
    state: AgentState
):

    question = state["question"]

    prompt = f"""
{SYSTEM_PROMPT}

User question:

{question}

Generate the SQL query.
"""

    response = model.invoke(prompt)

    sql = response.content.strip()

    sql = sql.replace(
        "```sql",
        ""
    )

    sql = sql.replace(
        "```",
        ""
    )

    return {
        "sql_query": sql
    }

def run_sql(
    state: AgentState
):

    sql = state["sql_query"]

    result = execute_sql(sql)

    return {
        "sql_result": str(result)
    }


def analyze_data(
    state: AgentState
):

    question = state["question"]

    result = state["sql_result"]

    prompt = f"""
You are a senior data analyst.

User question:

{question}

SQL result:

{result}

Analyze the data.

Identify important:

- trends
- increases
- decreases
- highest values
- lowest values
- comparisons
- business insights

Never invent data.
"""

    response = model.invoke(prompt)

    return {
        "analysis": response.content
    }


def generate_answer(
    state: AgentState
):

    prompt = f"""
Answer the user's question using
the following analysis.

Question:
{state["question"]}

Analysis:
{state["analysis"]}

SQL result:
{state["sql_result"]}

Give a simple and accurate business answer.

Include important numbers when available.
"""

    response = model.invoke(prompt)

    return {
        "final_answer": response.content
    }