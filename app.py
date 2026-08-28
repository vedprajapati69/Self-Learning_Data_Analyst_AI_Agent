import streamlit as st

from agent.graph import graph


# Page configuration
st.set_page_config(
    page_title="AI Data Analyst",
    page_icon="🤖",
    layout="wide"
)


# Title
st.title("🤖 Self-Learning AI Data Analyst")

st.write(
    "Ask questions about your sales data using natural language."
)


# User input
question = st.text_input(
    "Ask your question:",
    placeholder="Example: What are the top 5 products by revenue?"
)


# Analyze button
if st.button("🔍 Analyze"):

    if question.strip() == "":
        st.warning("Please enter a question.")

    else:

        with st.spinner("Analyzing your data..."):

            try:

                result = graph.invoke(
                    {
                        "question": question
                    }
                )

                # Show SQL
                st.subheader("🧾 SQL Query")

                st.code(
                    result["sql_query"],
                    language="sql"
                )

                # Show analysis
                st.subheader("📊 Analysis")

                st.write(
                    result["analysis"]
                )

                # Show final answer
                st.subheader("💡 Final Answer")

                st.success(
                    result["final_answer"]
                )

            except Exception as e:

                st.error(
                    f"Something went wrong: {e}"
                )