"""Types."""

from __future__ import annotations

from enum import IntEnum

from pydantic import BaseModel, Field


class Tier(IntEnum):
    LEVEL_1 = 1
    LEVEL_2 = 2
    LEVEL_3 = 3


class GaiaTask(BaseModel):
    tid: str
    tier: Tier
    question: str
    answer: str
    needed_tools: list[str] = Field(default_factory=list)


class ToolCall(BaseModel):
    name: str
    arg: str
    result: str


class AgentRun(BaseModel):
    tid: str
    tier: int
    final_answer: str
    tool_calls: list[ToolCall] = Field(default_factory=list)


class Verdict(BaseModel):
    judge: str
    correct: bool
    confidence: float = Field(ge=0, le=1)


class CouncilOutcome(BaseModel):
    tid: str
    tier: int
    verdicts: list[Verdict]
    majority_correct: bool
    agreement: float = Field(ge=0, le=1)
