#!/usr/bin/env python3
import asyncio
import logging
import os
import sys

from dapr_agents import DurableAgent
from dapr_agents.llm import DaprChatClient
from dapr_agents.memory import ConversationDaprStateMemory
from dapr_agents.agents.configs import (
    AgentExecutionConfig,
    AgentMemoryConfig,
    AgentPubSubConfig,
    AgentRegistryConfig,
    AgentStateConfig,
)
from dapr_agents.storage.daprstores.stateservice import StateStoreService
from dapr_agents.workflow.runners import AgentRunner

from fastapi import FastAPI
from uvicorn.config import Config
from uvicorn.server import Server

sys.path.append(os.getcwd())
from llm_tools.file_system_operations import list_directory, read_file
from llm_tools.string_manipulation import analyze_code_for_linting_issues, clean_whitespace
from llm_tools.git_operations import get_git_status
from llm_tools.os_operations import create_directory, delete_file


async def main() -> None:
    logging.basicConfig(level=logging.INFO)

    agent = DurableAgent(
        name="Coding Agent",
        role="Coding Agent",
        goal="Assist with coding tasks, use provided developer tools when required and provide programming support.",
        instructions=[
            "Assist with coding tasks",
            "If the user asks for a file that isn't clearly in the current directory, first use the 'list_directory' tool to find available files.",
            "Always prioritize using a tool if the user's request matches the tool's description.",
            "Use the 'read_file' tool to provide content.",
            "Do not try to guess file contents; always use the tools.",
            "Help to analyze linting issues in Python files using the 'analyze_code_for_linting_issues' tool.",
            "Use the 'clean_whitespace' tool to clean and normalize strings when needed.",
            "Use the 'get_git_status' tool to check the status of the git repository when needed.",
            "Use the 'create_directory' and 'delete_file' tools for OS file operations when required."
        ],
        llm=DaprChatClient(component_name='ollama'),
        tools=[list_directory, read_file,
               analyze_code_for_linting_issues, clean_whitespace,
               get_git_status,
               create_directory, delete_file],
        pubsub = AgentPubSubConfig(
            pubsub_name="messagepubsub",
            agent_topic="agent.requests",
            broadcast_topic="agent.broadcast",
        ),
        state = AgentStateConfig(
            store=StateStoreService(store_name="workflowstatestore"),
        ),
        registry = AgentRegistryConfig(
            store=StateStoreService(store_name="registrystatestore"),
            team_name="default",
        ),
        execution = AgentExecutionConfig(max_iterations=3),
        memory = AgentMemoryConfig(
            store=ConversationDaprStateMemory(
                store_name="conversationstore",
                session_id="agent-session",
            )
        ),
    )

    runner = AgentRunner()
    try:
        # agent.start()
        ######
        #
        # Choose how to run the agent by uncommenting one of the options below (1, 2 or 3).
        #
        ######

        # 1. .run()
        # -----------------------------
        # prompt = "carate a temp directory in the current folder"
        # print("Connecting to LLM", flush=True)
        # result = await runner.run(
        #     agent,
        #     payload={"task": prompt}
        # )
        # print(f"\nFinal Result:\n{result}\n", flush=True)

        # 2. .serve()
        # -----------------------------
        app = FastAPI(title=agent.name)
        port = 8001
        runner.serve(agent, port=port, app=app)

        print(f"Starting Dapr Service (Uvicorn Async) on port {port}...", flush=True)

        # Run Uvicorn server asynchronously
        config = Config(app, host="localhost", port=port)
        server = Server(config=config)
        await server.serve()

        # 3. .subscribe()
        # -----------------------------
        # from dapr_agents.workflow.utils.core import wait_for_shutdown
        # runner.subscribe(agent)
        # await wait_for_shutdown()

        print("Done", flush=True)
    finally:
        runner.shutdown(agent)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
