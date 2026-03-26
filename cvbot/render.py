from __future__ import annotations

from pathlib import Path

from cvbot.io_utils import ensure_dir
from cvbot.models import CandidateProfile, TailoredOutputs


def write_outputs(out_dir: Path, profile: CandidateProfile, docs: TailoredOutputs) -> None:
    ensure_dir(out_dir)
    (out_dir / "CV.md").write_text(docs.cv_markdown.strip() + "\n", encoding="utf-8")
    (out_dir / "MotivationLetter.md").write_text(
        docs.motivation_letter_markdown.strip() + "\n",
        encoding="utf-8",
    )
    (out_dir / "profile.json").write_text(
        profile.model_dump_json(indent=2),
        encoding="utf-8",
    )

