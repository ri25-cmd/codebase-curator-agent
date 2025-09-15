Codebase Curator 🤖
An autonomous AI agent that proactively finds, fixes, and submits pull requests for issues in your codebase, acting as an AI-powered teammate to improve code quality and developer productivity.

✨ Demo
Here is the agent in action, performing an end-to-end run on a sample repository.

(IMPORTANT: You should record a short GIF of your agent running and place it here. This is the most powerful part of the README. Use a tool like Giphy Capture or Kap to record your screen.)

## The Problem
Software development teams spend thousands of hours manually maintaining code quality. Issues like missing documentation, inconsistent styling, and outdated dependencies create technical debt that slows down innovation. Current tools like linters can find problems, but they still require a developer to manually write the fix, create a branch, and open a pull request.

This manual process is slow, tedious, and distracts engineers from building core features.

## Our Solution: An Autonomous AI Teammate
The Codebase Curator is not just a tool—it's an autonomous agent. It takes on the role of a junior developer, performing the entire maintenance workflow with no human intervention.

It takes initiative: It scans a repository to find problems.

It reasons and acts: It uses Generative AI to write the necessary code to fix them.

It follows best practices: It creates a new branch, commits its work, and submits a clean, descriptive pull request for a human to review.

This allows development teams to automate code maintenance, enforce quality standards, and free up their engineers to focus on what matters most.

## 🛠️ Tech Stack
Backend: Python 3.9+

Generative AI: Google Gemini 1.5 Flash API

Version Control: Git (GitPython library)

GitHub Integration: GitHub API (PyGithub library)

Code Analysis: Python's Abstract Syntax Tree (ast) module for accurate and safe code parsing.

## 🚀 Getting Started
Follow these steps to get the Codebase Curator running on your local machine.

1. Prerequisites
Python 3.9+

Git installed on your system

A Google AI API Key

A GitHub Personal Access Token with full repo scopes.

2. Installation & Setup
Clone the repository:

git clone [https://github.com/YOUR_USERNAME/codebase-curator.git](https://github.com/YOUR_USERNAME/codebase-curator.git)
cd codebase-curator

Create and activate a virtual environment:

# For Windows
python -m venv venv
venv\Scripts\activate

# For macOS/Linux
python3 -m venv venv
source venv/bin/activate

Install the required dependencies:

pip install -r requirements.txt

Configure your environment variables:

Rename the .env.example file to .env.

Open the .env file and add your secret keys:

GOOGLE_API_KEY="YOUR_GOOGLE_AI_API_KEY"
GITHUB_TOKEN="YOUR_GITHUB_PERSONAL_ACCESS_TOKEN"

## 🏃‍♂️ How to Run
Set the Target Repository:

Open the main.py file.

Change the TARGET_REPO_URL variable to the URL of the public GitHub repository you want the agent to fix.

Execute the Agent:

Run the main script from your terminal:

python main.py

The agent will now begin its workflow. You can watch its progress in the terminal, and a link to the final pull request will be printed at the end.

## 🔮 Future Work
This project is a proof-of-concept with a powerful framework. The agent's capabilities can be extended to:

Fix failing unit tests: Automatically analyze test failures, ask the AI for a fix, and validate it.

Update outdated dependencies: Scan requirements.txt or package.json, find newer versions, and create a PR to update them.

Perform complex refactoring: Identify overly complex "code smells" and use AI to refactor them into cleaner, more maintainable code.

Triage GitHub Issues: Read new issues, ask clarifying questions, and apply appropriate labels.

Built with ❤️ for the HackOmatic 2025: Agentic AI Hackathon.