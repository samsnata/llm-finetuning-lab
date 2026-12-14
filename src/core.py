"""Leakage-resistant dataset splitting and format checks for SFT research."""
from dataclasses import dataclass
from hashlib import sha256
from collections import defaultdict

@dataclass(frozen=True)
class Example:
    group_id: str
    instruction: str
    response: str

def split(examples: list[Example], *, train_percent: int = 80) -> dict[str, list[Example]]:
    if not 1 <= train_percent <= 99:
        raise ValueError("Train percentage must be 1..99")
    if not examples:
        raise ValueError("Empty dataset")
    output: dict[str, list[Example]] = defaultdict(list)
    seen_pairs = {}
    for item in examples:
        if not all((item.group_id.strip(), item.instruction.strip(), item.response.strip())):
            raise ValueError("Incomplete sample")
        key = item.instruction.strip().casefold()
        if key in seen_pairs and seen_pairs[key] != item.group_id:
            raise ValueError("Duplicate instruction crosses groups")
        seen_pairs[key] = item.group_id
        bucket = int(sha256(item.group_id.encode()).hexdigest(), 16) % 100
        output["train" if bucket < train_percent else "validation"].append(item)
    return {"train": output["train"], "validation": output["validation"]}
