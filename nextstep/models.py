"""Data contracts shared by the UI, retrieval, generation, and tests."""
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class Profile(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    re_enrolled: bool = True
    concern: str = Field(min_length=8, max_length=1200)
    barrier: Literal["Work/family", "Finances", "Academic support"]
    career: Literal["Business/management", "Another field", "Not sure"]
    format: Literal["Explore", "Online", "In-person", "Competency-based"]
    learning: Literal["Independent", "Regular deadlines", "In-person support"]
    hours: int = Field(ge=0, le=40)
    credits: int = Field(ge=0, le=200)
    internet: bool
    san_marcos_access: bool
    budget_concern: bool
    wants_alternatives: bool


class Plan(BaseModel):
    """Model output: program names, links, and facts come from the catalog instead."""
    model_config = ConfigDict(extra="forbid")
    summary: str = Field(min_length=10, max_length=400)
    stay_action: str = Field(min_length=10, max_length=400)
    program_id: str | None
    fit_reason: str = Field(min_length=5, max_length=400)
    tradeoff: str = Field(min_length=5, max_length=400)
    next_step: str = Field(min_length=10, max_length=400)
    advisor_message: str = Field(min_length=10, max_length=650)
    clarify_question: str | None
    evidence_ids: list[str] = Field(min_length=1, max_length=6)


class Outcome(BaseModel):
    status: Literal["ready", "blocked", "needs_information", "unavailable"]
    mode: str
    message: str
    plan: Plan | None = None
    candidate_ids: list[str] = Field(default_factory=list)
    evidence: list[dict] = Field(default_factory=list)
    notices: list[str] = Field(default_factory=list)
    events: list[dict] = Field(default_factory=list)
