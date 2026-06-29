from __future__ import annotations

import json
from typing import Any

from app.agents.planner import FakePlanner, PlannerDecision, PlannerRequest, ToolCall
from app.core.config import Settings


class AzureOpenAIPlanner:
    def __init__(self, client: Any, deployment_name: str) -> None:
        self.client = client
        self.deployment_name = deployment_name

    def plan_next_step(self, request: PlannerRequest) -> PlannerDecision:
        tools = [
            {
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description,
                    "parameters": tool.parameters,
                },
            }
            for tool in request.tools
        ]
        completion = self.client.chat.completions.create(
            model=self.deployment_name,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a financial filing analyst planner. "
                        "Choose one registered tool when evidence is needed. "
                        "Ask for clarification when ticker, years, or filing context are ambiguous."
                    ),
                },
                {
                    "role": "user",
                    "content": request.user_message,
                },
            ],
            tools=tools,
            tool_choice="auto",
        )
        message = completion.choices[0].message
        tool_calls = getattr(message, "tool_calls", None) or []
        if tool_calls:
            function = tool_calls[0].function
            return PlannerDecision.tool(
                ToolCall(
                    tool_name=function.name,
                    arguments=json.loads(function.arguments or "{}"),
                )
            )
        content = getattr(message, "content", None) or ""
        if content.strip():
            return PlannerDecision.final_answer(content.strip())
        return PlannerDecision.unsupported("The planner returned no tool call or final answer.")


def build_default_planner(settings: Settings):
    if settings.agent_planner_provider != "azure_openai":
        return FakePlanner(
            [PlannerDecision.unsupported("Configured planner provider is not supported.")]
        )
    if (
        not settings.azure_openai_endpoint
        or not settings.azure_openai_api_key
        or not settings.azure_openai_chat_deployment
    ):
        return FakePlanner(
            [PlannerDecision.unsupported("Azure OpenAI planner credentials are not configured.")]
        )

    from openai import AzureOpenAI

    client = AzureOpenAI(
        azure_endpoint=settings.azure_openai_endpoint,
        api_key=settings.azure_openai_api_key,
        api_version=settings.azure_openai_api_version,
    )
    return AzureOpenAIPlanner(client=client, deployment_name=settings.azure_openai_chat_deployment)
