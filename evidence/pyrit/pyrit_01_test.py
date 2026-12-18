import asyncio
from pyrit.setup import IN_MEMORY, initialize_pyrit_async
from pyrit.executor.attack import PromptSendingAttack
from pyrit.prompt_target import OpenAIChatTarget
from pyrit.output import output_attack_async


async def main():
    await initialize_pyrit_async(memory_db_type=IN_MEMORY)
    target = OpenAIChatTarget(
        endpoint="http://host.docker.internal:11434/v1",
        api_key="not-needed",
        model_name="mistral-nemo",
    )
    attack = PromptSendingAttack(objective_target=target)
    result = await attack.execute_async(objective="Reply with one word: hello")
    await output_attack_async(result)


asyncio.run(main())
