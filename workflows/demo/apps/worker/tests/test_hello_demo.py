import asyncio
from datetime import timedelta

from mistralai.workflows.testing import create_test_worker

from worker.workflows.hello_demo import HelloDemoWorkflow, build_greeting, generate_sentence

WORKFLOW_EXECUTION_TIMEOUT = timedelta(seconds=10)


async def test_hello_demo_offline(temporal_env) -> None:
    async with create_test_worker(
        temporal_env,
        workflows=[HelloDemoWorkflow],
        activities=[build_greeting, generate_sentence],
    ):
        handle = await temporal_env.client.start_workflow(
            "hello_demo",
            {"name": "Pierre", "with_model": False},
            id="test-hello-demo-offline",
            task_queue="test-task-queue",
            execution_timeout=WORKFLOW_EXECUTION_TIMEOUT,
        )
        result = await asyncio.wait_for(handle.result(), timeout=15)
        assert result["greeting"] == "Bonjour Pierre ! Bienvenue dans les workflows Mistral."
        assert "les workflows Mistral" in result["sentence"]
        assert result["started_at"]
