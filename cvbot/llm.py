from __future__ import annotations

import json

from openai import OpenAI

from cvbot.models import CandidateProfile, GithubProfile, JobPosting, TailoredOutputs
from cvbot.prompts import EXTRACT_PROFILE_PROMPT, GENERATE_DOCS_PROMPT


def build_openai_client(api_key: str) -> OpenAI:
    return OpenAI(api_key=api_key)


def _load_json_from_response(text: str) -> dict:
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.strip("`")
        if cleaned.startswith("json"):
            cleaned = cleaned[4:].strip()
    return json.loads(cleaned)


def extract_candidate_profile(
    client: OpenAI,
    model: str,
    linkedin_text: str,
    github_profile: GithubProfile | None,
    output_language: str = "en",
) -> CandidateProfile:
    schema = CandidateProfile.model_json_schema()
    payload = {
        "linkedin_text": linkedin_text,
        "github_profile": github_profile.model_dump() if github_profile else None,
        "output_language_hint": output_language,
    }

    response = client.responses.create(
        model=model,
        input=[
            {"role": "system", "content": EXTRACT_PROFILE_PROMPT},
            {
                "role": "user",
                "content": (
                    "Extract candidate profile JSON from this data.\n\n"
                    f"SCHEMA:\n{json.dumps(schema, indent=2)}\n\n"
                    f"DATA:\n{json.dumps(payload, indent=2)}"
                ),
            },
        ],
    )
    data = _load_json_from_response(response.output_text)
    return CandidateProfile.model_validate(data)


def generate_tailored_documents(
    client: OpenAI,
    model: str,
    candidate_profile: CandidateProfile,
    job_posting: JobPosting,
    output_language: str = "en",
) -> TailoredOutputs:
    response = client.responses.create(
        model=model,
        input=[
            {"role": "system", "content": GENERATE_DOCS_PROMPT},
            {
                "role": "user",
                "content": json.dumps(
                    {
                        "candidate_profile": candidate_profile.model_dump(),
                        "job_posting": job_posting.model_dump(),
                        "output_language_hint": output_language,
                        "required_output_json_schema": {
                            "cv_markdown": "string",
                            "motivation_letter_markdown": "string",
                        },
                    },
                    indent=2,
                ),
            },
        ],
    )

    data = _load_json_from_response(response.output_text)
    return TailoredOutputs.model_validate(data)

