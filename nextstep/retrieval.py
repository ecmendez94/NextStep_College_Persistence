"""Local lexical RAG: no API calls or student data are needed to build the index."""
import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .models import Profile

ROOT = Path(__file__).resolve().parents[1]


def load_data(data_dir: Path | None = None):
    directory = data_dir or ROOT / "data"
    programs = json.loads((directory / "programs.json").read_text())
    guides = json.loads((directory / "support_guide.json").read_text())
    if not programs or not guides:
        raise ValueError("The reviewed directory and support guide must not be empty.")
    ids = [p["id"] for p in programs] + [g["id"] for g in guides]
    if len(ids) != len(set(ids)):
        raise ValueError("Evidence IDs must be unique.")
    return programs, guides


def match_programs(profile: Profile, programs: list[dict]) -> list[dict]:
    """Preference matching, not admissions or a scientifically validated fit score."""
    if not profile.wants_alternatives or profile.career != "Business/management" or profile.hours < 4:
        return []
    matches = []
    for program in programs:
        online = "Online" in program["tags"]
        if online and not profile.internet:
            continue
        if "In-person" in program["tags"] and not profile.san_marcos_access:
            continue
        if profile.format != "Explore" and profile.format not in program["tags"]:
            continue
        score = 2 if program["learning"] == profile.learning else 0
        score += int(profile.format in program["tags"])
        matches.append({**program, "preference_points": score})
    # Ties keep directory order (sorted() is stable), so the file's order sets priority.
    return sorted(matches, key=lambda p: -p["preference_points"])


def retrieve(profile: Profile, candidates: list[dict], guides: list[dict]) -> list[dict]:
    """Retrieve evidence only after constraints have filtered program candidates."""
    documents = [
        {"id": g["id"], "title": g["title"], "text": g["text"],
         "source_url": g["source_url"], "reviewed_on": g["reviewed_on"], "kind": g["kind"]}
        for g in guides
    ] + [
        {"id": p["id"], "title": p["name"], "text": p["facts"] + " " + p["tradeoff"],
         "source_url": p["source_url"], "reviewed_on": p["reviewed_on"], "kind": "Official program source; summarized snapshot"}
        for p in candidates
    ]
    query = f"{profile.barrier} {profile.concern} {profile.learning} {profile.format}"
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform(d["text"] for d in documents)
    scores = cosine_similarity(vectorizer.transform([query]), matrix)[0]
    ranked = sorted(range(len(documents)), key=lambda i: -float(scores[i]))
    selected = ranked[:3]
    # Always retain the barrier-specific guide and the leading candidate's source.
    guide_id = {"Work/family":"guide-work", "Finances":"guide-finances", "Academic support":"guide-academic"}[profile.barrier]
    for wanted in [guide_id] + [p["id"] for p in candidates]:
        index = next(i for i, d in enumerate(documents) if d["id"] == wanted)
        if index not in selected:
            selected.append(index)
    return [{**documents[i], "retrieval_score": round(float(scores[i]), 4)} for i in selected]
