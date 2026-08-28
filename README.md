# 🤖 Self-Learning AI Data Analyst Agent

An AI-powered Data Analyst Agent that allows users to ask questions about sales data using natural language.

The project uses an LLM, LangGraph, SQL, SQLite, Pandas, and Streamlit to convert natural-language questions into SQL queries, analyze the results, and generate easy-to-understand business insights.

## 🎯 Project Objective

The main objective of this project is to build an AI Data Analyst that can:

* Understand natural-language questions
* Generate SQL queries automatically
* Query a sales database
* Analyze sales data
* Generate business insights
* Display results through a web interface
* Collect user feedback
* Learn useful patterns from previous interactions
* Improve future answers using previous experiences

## 📊 Dataset

The project uses a synthetic sales dataset containing:

* 100 unique products
* 12 months of sales data
* 1,200 total records
* Multiple product categories

### Dataset columns

| Column       | Description             |
| ------------ | ----------------------- |
| `date`       | Sales date              |
| `product`    | Product name            |
| `category`   | Product category        |
| `quantity`   | Number of products sold |
| `unit_price` | Price per product       |
| `revenue`    | Total revenue           |

## 🏗️ Project Architecture

```text
                    USER
                      │
                      ↓
              Streamlit UI
                      │
                      ↓
               LangGraph Agent
                      │
                      ↓
             Understand Question
                      │
                      ↓
               Generate SQL
                      │
                      ↓
               Validate SQL
                      │
                      ↓
               SQLite Database
                      │
                      ↓
                Analyze Data
                      │
                      ↓
              Generate Answer
                      │
                      ↓
               User Feedback
                      │
              ┌───────┴───────┐
              ↓               ↓
            Good             Bad
              ↓               ↓
       Save Experience   Analyze Mistake
              ↓               ↓
              └───────┬───────┘
                      ↓
              Learning System
                      ↓
                Future Answers
```

## 🛠️ Technologies Used

### Python

Main programming language used to develop the project.

### Pandas

Used for reading and processing the sales dataset.

### SQLite

Used to store the sales data in a relational database.

### SQLAlchemy

Used to connect Python with the SQLite database.

### LangChain

Used for connecting the LLM with application components and tools.

### LangGraph

Used to create the multi-step AI Agent workflow.

### OpenAI

Used as the Large Language Model for understanding questions, generating SQL, and analyzing results.

### Streamlit

Used to create the web-based user interface.



## ⚙️ Installation


### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project

```bash
cd self_learning_data_agent
```

### 3. Create a virtual environment

Windows:

```bash
python -m venv .venv
```

Activate it:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔑 Environment Variables

Create a `.env` file in the project root:

```text
OPENAI_API_KEY=your_api_key_here
```

## ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.



## 🔄 Agent Workflow

The current AI Agent follows this workflow:

```text
User Question
      ↓
Generate SQL
      ↓
Execute SQL
      ↓
Analyze Result
      ↓
Generate Final Answer
```

The future self-learning version will extend this workflow:

```text
User Question
      ↓
Retrieve Previous Experiences
      ↓
Generate SQL
      ↓
Validate SQL
      ↓
Execute SQL
      ↓
Analyze Result
      ↓
Generate Answer
      ↓
Evaluate Answer
      ↓
User Feedback
      ↓
Store Experience
      ↓
Generate Learning Lesson
      ↓
Improve Future Responses
```

## 🧠 Self-Learning Mechanism

The project uses a feedback-based learning approach.

For every interaction, the system can store:

```text 
Question SQL Query Answer User Feedback Lesson Timestamp
```

For example:

```text
Question:
Why did sales decrease in July?

Feedback:
Not useful

Reason:
The agent did not compare July with June.

Lesson:
For sales-decrease questions, compare the current
period with the previous period and identify the
products responsible for the decrease.
```

When a similar question is asked again, the system can retrieve this previous experience and provide the lesson to the AI Agent.




## 🎓 Learning Outcomes

By completing this project, you will learn:

* Python
* Pandas
* SQL
* SQLite
* Data Analysis
* LLMs
* Prompt Engineering
* LangChain
* LangGraph
* AI Agents
* Tool Calling
* Agent Memory
* RAG
* Vector Databases
* Feedback Loops
* AI Evaluation
* Streamlit
* Data Visualization


## ⭐ Project Goal

The goal of this project is to demonstrate how an AI Agent can combine:

```text
LLM
+
SQL
+
Tools
+
LangGraph
+
Memory
+
Feedback
+
Learning
+
Data Analysis
```

to create an intelligent and continuously improving AI Data Analyst.
