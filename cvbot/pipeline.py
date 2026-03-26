from __future__ import annotations

from pathlib import Path

from cvbot.config import Settings
from cvbot.github_source import fetch_github_profile
from cvbot.job_source import job_from_text_file, job_from_url
from cvbot.linkedin_source import read_linkedin_content
from cvbot.llm import build_openai_client, extract_candidate_profile, generate_tailored_documents
from cvbot.models import CandidateProfile, JobPosting, TailoredOutputs


def build_profile_and_docs(
    settings: Settings,
    linkedin_path: Path,
    github_username: str | None,
    job_path: Path | None = None,
    job_url: str | None = None,
) -> tuple[CandidateProfile, JobPosting, TailoredOutputs]:
    linkedin_text = read_linkedin_content(linkedin_path)

    if not linkedin_text:
        raise RuntimeError("LinkedIn input is empty. Please provide profile text or PDF content.")

    if not job_path and not job_url:
        raise RuntimeError("Provide either --job or --job-url.")
    if job_path and job_url:
        raise RuntimeError("Use only one of --job or --job-url.")

    job_posting = job_from_text_file(job_path) if job_path else job_from_url(job_url or "")

    github_profile = None
    if github_username:
        github_profile = fetch_github_profile(github_username, token=settings.github_token)

    client = build_openai_client(settings.openai_api_key)
    profile = extract_candidate_profile(
        client=client,
        model=settings.openai_model,
        linkedin_text=linkedin_text,
        github_profile=github_profile,
        output_language=settings.output_language,
    )
    docs = generate_tailored_documents(
        client=client,
        model=settings.openai_model,
        candidate_profile=profile,
        job_posting=job_posting,
        output_language=settings.output_language,
    )
    return profile, job_posting, docs

