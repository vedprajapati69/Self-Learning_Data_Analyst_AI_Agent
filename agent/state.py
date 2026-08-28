from typing import TypedDict


class AgentState(TypedDict):          # agentstate is one type of datastructure that store all imfo.
                                    # typedict is a python dictionary that stores keys and values   
    question: str

    sql_query: str

    sql_result: str

    analysis: str

    final_answer: str

    feedback: str