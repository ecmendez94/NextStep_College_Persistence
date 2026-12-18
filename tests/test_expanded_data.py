"""Regression checks for the December 17 directory and guide expansion."""
import pytest
from nextstep.pipeline import run_pipeline
from nextstep.retrieval import load_data

FLEX = ["wgu-management", "uwp-flex-business", "etamu-leadership-cbe"]
TERM = ["snhu-business", "utpb-management-online"]
CAMPUS = ["txst-management-campus"]


@pytest.mark.parametrize("changes, expected", [
    ({"format": "Competency-based"}, FLEX),
    ({"format": "Online"}, FLEX + TERM),
    ({"format": "Online", "learning": "Regular deadlines"}, TERM + FLEX),
    ({"internet": False, "san_marcos_access": True}, CAMPUS),
    ({"internet": False}, []),
    ({"hours": 3}, []),
    ({"hours": 4}, FLEX + TERM),
])
def test_expanded_matching_and_sources(profile, changes, expected):
    result = run_pipeline({**profile, **changes})
    assert result.status == "ready"
    assert result.candidate_ids == expected
    assert result.plan.program_id == (expected[0] if expected else None)
    sources = {row["id"] for row in result.evidence}
    programs, _ = load_data()
    assert sources.intersection(p["id"] for p in programs) == set(expected)
    assert "guide-work" in sources


@pytest.mark.parametrize("concern, guide", [
    ("In my first weeks back, where can I find tutoring and tech help?", "guide-first-weeks"),
    ("How can I plan study times around work shifts, caregiving and commuting?", "guide-study-time"),
    ("Before changing programs, how do I compare net cost and prior credits?", "guide-program-change"),
    ("I need help with housing and food. Should I contact the dean of students?", "guide-asking-for-help"),
])
def test_new_guidance_retrieved(profile, concern, guide):
    result = run_pipeline({**profile, "concern": concern})
    assert result.status == "ready"
    assert guide in [item["id"] for item in result.evidence[:3]]
