# Dapr Agents coding agent assignment

Your task is to make a coding agent using the starter provided in this repository.
The expectation is to use 2-4 hours. It should not be necessary to spend >4 hours.

## Resource
- [Dapr Agents docs](https://v1-16.docs.dapr.io/developing-applications/dapr-agents/)
- [Dapr Python SDK docs](https://docs.dapr.io/developing-applications/sdks/python)

## Pre-requisites

This starter assumes you are running the following:
- [Ollama](https://ollama.com/download) on port 11434 with [llama3.2:latest](https://ollama.com/library/llama3.2:latest).
- [Redis](https://redis.io/docs/getting-started/installation/) on port 6379 with no authentication.

You can modify the components directly in the `./components` directory if you need to change these configuration.

You will also need to install:
- [Dapr CLI](https://docs.dapr.io/getting-started/install-dapr-cli/)
- [Python](https://www.python.org/downloads/)

## Task 1

The first task is to edit the `main.py` and choose how the agent should run; `serve`, `run`, `subscribe` and then execute the program.

### Deliverable
Show a running agent and articulate _why_ you chose this method for the agent to run for this particular use case.

### Solution 1
Modified the code to use Serve.
I have decided to implement the serve approach because it allows users to call the agent easily as a REST API.

## Task 2

Implement `tools` relevant for an agent to assist a developer with coding tasks.

Suggestions for tools:
1. Filesystem operations
2. String manipulation
3. Git operations
4. OS operations

### Deliverable
Explain the details of the implementations and explain why the tool is relevant for a coding agent.

### Solution 2
Tools allow the agent to perform actions that large language models (LLMs) cannot do on their own. By connecting to external interfaces, the agent can provide more reliable and accurate answers.
The tools I've built are located in the 'tools' folders and use the dapr_agents.tool decorator. They assist the LLM with Filesystem operations, String manipulation, Git operations andOS operations

## Task 3

Demonstrate your understanding of the Dapr Agents framework, dependencies and the code execution of the agent.

### Deliverable
Demonstrate the agent using the implemented tool(s) to help you with a coding task.
Explain what is happening during the execution flow of the agent and how it is interacting with Dapr and it's components.

### Solution 3
The tools function as external service interfaces that the agent's LLM invokes via Dapr Service Invocation. The Dapr sidecar intercepts these tool requests and routes them to the local application process. This allows the Python function to execute deterministic operations (like read_file or analyze_code_for_linting_issue), with the results saved using the Dapr State Management building block to maintain conversational memory for the future requests.

Use below given command to run the agent.
dapr run --app-id coding-agent --app-port 8001 --resources-path .\ai-eng\coding-agent\components python .\ai-eng\coding-agent\main.py