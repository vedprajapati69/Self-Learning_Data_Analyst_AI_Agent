
from langgraph.graph import (
    StateGraph,
    START,
    END
)

from agent.state import AgentState

from agent.nodes import (
    generate_sql,
    run_sql,
    analyze_data,
    generate_answer
)

builder = StateGraph(
    AgentState
)


builder.add_node(
    "generate_sql",
    generate_sql
)

builder.add_node(
    "run_sql",
    run_sql
)

builder.add_node(
    "analyze_data",
    analyze_data
)

builder.add_node(
    "generate_answer",
    generate_answer
)


builder.add_edge(
    START,
    "generate_sql"
)

builder.add_edge(
    "generate_sql",
    "run_sql"
)

builder.add_edge(
    "run_sql",
    "analyze_data"
)

builder.add_edge(
    "analyze_data",
    "generate_answer"
)

builder.add_edge(
    "generate_answer",
    END
)


graph = builder.compile()


if __name__ == "__main__":

    result = graph.invoke(
        {
            "question":
            "What are the top 5 products by revenue?"
        }
    )

    print(
        "\nFINAL ANSWER:\n"
    )

    print(
        result["final_answer"]
    )