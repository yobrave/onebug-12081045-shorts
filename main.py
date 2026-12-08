import os

RULES = {
    "source": "entry.txt",
    "gate": 280,
    "fallback_dir": "out",
    "artifact": "entry.txt",
}


def collect(rules: dict) -> str:
    src = rules["source"]
    base = __import__("pathlib").Path(__file__).resolve().parent
    text = (base / src).read_text(encoding="utf-8").strip()
    cap = rules["gate"]
    if not text or text.isspace() or len(text) > cap:
        raise SystemExit(f"gate: {len(text)} chars vs cap {cap}")
    return text


def emit(text: str, rules: dict) -> str:
    p = __import__("pathlib").Path
    box = p(os.environ.get("MAKEFUN_OUTPUT_DIR") or rules["fallback_dir"])
    box.mkdir(parents=True, exist_ok=True)
    spot = box / rules["artifact"]
    spot.write_text(text, encoding="utf-8")
    return str(spot)


if __name__ == "__main__":
    body = collect(RULES)
    print(f"formula {len(body)} chars -> {emit(body, RULES)}")
