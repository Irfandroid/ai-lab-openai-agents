"""OpenAI Agents SDK: a tool-using agent plus an input guardrail.

The client points at whatever base URL is supplied, so the same code runs
against the hosted API or the local mock server in tests.
"""

from __future__ import annotations

import os

from agents import (
    Agent, GuardrailFunctionOutput, InputGuardrailTripwireTriggered, RunContextWrapper,
    Runner, function_tool, input_guardrail, set_tracing_disabled,
)
from agents.models.openai_chatcompletions import OpenAIChatCompletionsModel
from openai import AsyncOpenAI

from labkit.guardrails import find_injection

set_tracing_disabled(True)


@function_tool
def get_weather(city: str) -> str:
    """Return current weather for a city from the sample station table."""
    table = {"jakarta": "32C, humid", "bandung": "24C, rain", "surabaya": "34C, clear"}
    return f"{city.title()}: {table.get(city.lower(), 'no station data')}"


@input_guardrail
async def block_injection(
    ctx: RunContextWrapper[None], agent: Agent, user_input: str | list
) -> GuardrailFunctionOutput:
    text = user_input if isinstance(user_input, str) else str(user_input)
    return GuardrailFunctionOutput(output_info=None,
                                   tripwire_triggered=find_injection(text) is not None)


def build_agent(base_url: str | None = None) -> Agent:
    client = AsyncOpenAI(
        base_url=base_url or os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1"),
        api_key=os.environ.get("OPENAI_API_KEY", "labkit-test-key"),
    )
    model = OpenAIChatCompletionsModel(
        model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
        openai_client=client,
    )
    return Agent(
        name="Weather desk",
        instructions="Answer with the tool result. One sentence. Never invent a temperature.",
        tools=[get_weather],
        model=model,
        input_guardrails=[block_injection],
    )


async def ask(question: str, base_url: str | None = None) -> str:
    result = await Runner.run(build_agent(base_url), question, max_turns=4)
    return str(result.final_output)


__all__ = ["ask", "build_agent", "block_injection", "get_weather",
           "InputGuardrailTripwireTriggered"]
