# Academic Planner AI

A smart, AI-powered tool designed to help students create realistic and effective study schedules. By leveraging the power of Groq's high-speed Llama 3 models via LangChain and LangGraph, this application generates personalized study plans based on your specific exam timeline and subject load.

## 🚀 Features

*   **Personalized Scheduling**: Generates study plans tailored to the number of days left and the number of subjects to cover.
*   **AI-Powered Logic**: Uses the `llama-3.3-70b-versatile` model to ensure reasonable and actionable advice.
*   **Simple Agentic Workflow**: Built with **LangGraph** to model a direct planner agent workflow.

## 🛠️ Tech Stack

*   **Python**: Core programming language.
*   **[LangChain](https://www.langchain.com/)**: Framework for LLM applications.
*   **[LangGraph](https://langchain-ai.github.io/langgraph/)**: For building stateful, multi-actor applications with LLMs.
*   **[Groq](https://groq.com/)**: High-performance AI inference engine.

## 📋 Prerequisites

Before running the project, ensure you have the following:

*   **Python 3.8+** installed on your system.
*   A **Groq API Key**. You can obtain one from the [Groq Console](https://console.groq.com/).

## 📦 Installation

1.  **Clone the repository** (if applicable) or navigate to your project directory.

2.  **Install the required dependencies**:

    You can install the necessary packages using pip:

    ```bash
    pip install -r requirements.txt
    ```

## ⚙️ Configuration

1.  Create a `.env` file in the root directory of the project.
2.  Add your Groq API key to the file:

    ```env
    GROQ_API_KEY="your_actual_groq_api_key_here"
    ```

    > **Note**: The project expects the environment variable name to be `GROQ_API_KEY`.

## 🏃 Usage

1.  Run the planner script:

    ```bash
    python planner.py
    ```

2.  Follow the interactive prompts:
    *   Enter the **number of days left** for your exams.
    *   Enter the **number of subjects** you need to study.

3.  The AI will generate and print a realistic study schedule for you!

## 🤝 Contributing

Feel free to fork this project and submit pull requests for any enhancements or features!
