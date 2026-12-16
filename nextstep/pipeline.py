"""Ordered workflow: validate → sanitize → match → retrieve → generate → verify."""
import json
from pydantic import ValidationError
from .models import Outcome, Plan, Profile
from .retrieval import load_data, match_programs, retrieve
from .generation import PracticeGenerator
from .safety import redact, looks_like_injection, unsafe_output


def validate_plan(plan: Plan, candidates: list[dict], evidence: list[dict]) -> None:
    allowed_programs = {p["id"] for p in candidates}
    allowed_sources = {e["id"] for e in evidence}
    if plan.program_id is not None and plan.program_id not in allowed_programs:
        raise ValueError("Recommendation violated candidate constraints.")
    if not set(plan.evidence_ids).issubset(allowed_sources):
        raise ValueError("Unknown evidence ID.")
    if plan.program_id and plan.program_id not in plan.evidence_ids:
        raise ValueError("Program recommendation needs its source.")
    text = json.dumps(plan.model_dump(), ensure_ascii=False)
    if unsafe_output(text):
        raise ValueError("Output safety check failed.")
    if "http://" in text or "https://" in text or "<script" in text.lower():
        raise ValueError("Generated links or markup are not allowed.")


def run_pipeline(data: dict, generator=None, mode="Practice") -> Outcome:
    events = []
    def event(layer, action):
        # Deliberately excludes profile text, identifiers, and generated content.
        events.append({"layer": layer, "action": action})

    try:
        profile = Profile.model_validate(data)
    except (ValidationError, TypeError):
        return Outcome(status="needs_information", mode=mode,
            message="Complete the check-in. Describe your concern in 8–1,200 characters and use valid study-hour and credit values.",
            events=[{"layer":"input validation", "action":"rejected"}])
    if not profile.re_enrolled:
        return Outcome(status="needs_information", mode=mode,
            message="This prototype is for students who already returned after stopping out. Ask a college coach about first-time or pre-return planning.")
    if looks_like_injection(profile.concern):
        event("input guardrail", "blocked")
        return Outcome(status="blocked", mode=mode,
            message="The message contains instructions that could redirect the assistant. Please describe the college barrier in your own words.", events=events)
    clean, kinds = redact(profile.concern)
    profile = profile.model_copy(update={"concern": clean})
    notices = ["Detected identifiers were removed before retrieval and generation."] if kinds else []
    event("input privacy", "redacted" if kinds else "passed")
    try:
        programs, guides = load_data()
        candidates = match_programs(profile, programs)
        evidence = retrieve(profile, candidates, guides)
        # Reviewed sources are data too. Fail closed if they contain attack markers.
        if any(looks_like_injection(e["text"]) or unsafe_output(e["text"]) for e in evidence):
            event("evidence guardrail", "blocked")
            return Outcome(status="blocked", mode=mode, message="The source library needs review before a plan can be created.", events=events)
    except (OSError, ValueError, KeyError):
        event("retrieval", "unavailable")
        return Outcome(status="unavailable", mode=mode, message="The reviewed source library could not be loaded. Please ask a coach for help.", events=events)
    event("retrieval", "completed")
    if generator is None and mode != "Practice":
        return Outcome(status="unavailable", mode=mode, message="Configure an API key for Live AI, or explicitly select Practice mode.", events=events)
    engine = generator or PracticeGenerator()
    try:
        raw_plan = engine.generate(profile, candidates, evidence)
        # Validate again even when a model SDK or test adapter already constructed it.
        plan = Plan.model_validate(raw_plan.model_dump() if isinstance(raw_plan, Plan) else raw_plan)
        validate_plan(plan, candidates, evidence)
    except Exception:
        # Do not expose raw provider errors: these can include request contents.
        event("generation/output validation", "withheld")
        return Outcome(status="unavailable", mode=mode,
            message="A validated plan could not be created. No unchecked response was shown. Try again, select Practice mode, or speak with your current advisor.",
            notices=notices, events=events)
    event("output checks", "passed")
    return Outcome(status="ready", mode=mode, message="Your next step is ready.", plan=plan,
        candidate_ids=[p["id"] for p in candidates], evidence=evidence, notices=notices, events=events)


def public_export(outcome: Outcome) -> str:
    """Only validated output and canonical evidence are downloadable, never the intake."""
    return json.dumps({"mode":outcome.mode, "status":outcome.status,
        "plan":outcome.plan.model_dump() if outcome.plan else None,
        "evidence":outcome.evidence}, indent=2, ensure_ascii=False)
