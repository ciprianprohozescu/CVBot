from __future__ import annotations

from pydantic import BaseModel, Field


class RepoSummary(BaseModel):
    name: str
    html_url: str | None = None
    description: str | None = None
    primary_language: str | None = None
    languages: dict[str, int] | None = None
    stars: int | None = None
    forks: int | None = None
    pushed_at: str | None = None


class GithubProfile(BaseModel):
    username: str
    name: str | None = None
    bio: str | None = None
    location: str | None = None
    blog: str | None = None
    company: str | None = None
    followers: int | None = None
    following: int | None = None
    public_repos: int | None = None
    repos: list[RepoSummary] = Field(default_factory=list)


class CandidateProfile(BaseModel):
    full_name: str | None = None
    headline: str | None = None
    location: str | None = None
    email: str | None = None
    phone: str | None = None
    links: list[str] = Field(default_factory=list)

    summary: str | None = None
    skills: list[str] = Field(default_factory=list)

    experience: list[dict] = Field(default_factory=list)
    education: list[dict] = Field(default_factory=list)
    projects: list[dict] = Field(default_factory=list)
    achievements: list[str] = Field(default_factory=list)

    github: GithubProfile | None = None

    source_notes: dict[str, str] = Field(default_factory=dict)


class JobPosting(BaseModel):
    title: str | None = None
    company: str | None = None
    location: str | None = None
    raw_text: str
    url: str | None = None


class TailoredOutputs(BaseModel):
    cv_markdown: str
    motivation_letter_markdown: str

