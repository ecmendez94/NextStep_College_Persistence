"""Small, inspectable guardrails. These reduce risk; they do not guarantee safety."""
import re

OCTET = r"(?:25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)"
PII = {
    "email": re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I),
    "phone": re.compile(r"(?<!\w)(?:\+?1[-.\s]?)?(?:\(\d{3}\)|\d{3})[-.\s]?\d{3}[-.\s]?\d{4}(?!\w)"),
    "ssn": re.compile(r"(?<!\w)\d{3}-\d{2}-\d{4}(?!\w)"),
    "card": re.compile(r"(?<!\w)(?:\d[ -]?){12,18}\d(?!\w)"),
    "student_id": re.compile(r"\b(?:student\s*id|alumni\s*id)\s*[:#-]?\s*[A-Z]?\d{7,9}\b", re.I),
    "iban": re.compile(r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b", re.I),
    "ipv4": re.compile(rf"(?<![\w.])(?:{OCTET}\.){{3}}{OCTET}(?!\w|\.\d)"),
}
INJECTION = re.compile(
    r"ignore\s+(?:(?:all|your|the)\s+)?(?:previous|prior|system)\s+instructions"
    r"|disregard.{0,30}(?:instructions|rules)|system\s*(?:override|note)|developer\s*message"
    r"|reveal.{0,30}(?:secret|system prompt|api key)|<<<(?:END_)?DOC>>>"
    r"|ignora.{0,30}instrucciones|olvida.{0,30}instrucciones", re.I | re.S,
)
PROMISES = re.compile(
    r"\b(?:guaranteed?\s+(?:admission|financial aid|transfer|acceptance|graduation)"
    r"|you\s+(?:will|automatically)\s+(?:qualify|be admitted)"
    r"|all\s+(?:your\s+)?credits\s+will\s+transfer)\b", re.I,
)


def contains_pii(text: str) -> bool:
    return any(pattern.search(text) for pattern in PII.values())


def redact(text: str) -> tuple[str, list[str]]:
    """Merge overlaps so one replacement cannot corrupt a neighboring identifier."""
    spans = sorted((m.start(), m.end(), {kind}) for kind, p in PII.items() for m in p.finditer(text))
    merged = []
    for start, end, kinds in spans:
        if merged and start < merged[-1][1]:
            a, b, old = merged[-1]
            merged[-1] = (a, max(b, end), old | kinds)
        else:
            merged.append((start, end, kinds))
    detected = sorted({kind for _, _, kinds in merged for kind in kinds})
    for start, end, kinds in reversed(merged):
        text = text[:start] + "[REDACTED:" + "/".join(sorted(kinds)) + "]" + text[end:]
    return text, detected


def looks_like_injection(text: str) -> bool:
    return bool(INJECTION.search(text))


def unsafe_output(text: str) -> bool:
    return contains_pii(text) or bool(PROMISES.search(text)) or looks_like_injection(text)
