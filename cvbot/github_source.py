from __future__ import annotations

from typing import Any

import requests

from cvbot.models import GithubProfile, RepoSummary


def _headers(token: str | None) -> dict[str, str]:
    hdrs = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "cvbot",
    }
    if token:
        hdrs["Authorization"] = f"Bearer {token}"
    return hdrs


def _get_json(url: str, token: str | None) -> Any:
    r = requests.get(url, headers=_headers(token), timeout=20)
    r.raise_for_status()
    return r.json()


def fetch_github_profile(username: str, token: str | None = None, max_repos: int = 20) -> GithubProfile:
    user = _get_json(f"https://api.github.com/users/{username}", token)
    repos_data = _get_json(
        f"https://api.github.com/users/{username}/repos?sort=updated&per_page={max_repos}",
        token,
    )

    repos: list[RepoSummary] = []
    for repo in repos_data:
        languages = None
        langs_url = repo.get("languages_url")
        if langs_url:
            try:
                languages = _get_json(langs_url, token)
            except requests.RequestException:
                languages = None

        repos.append(
            RepoSummary(
                name=repo.get("name", ""),
                html_url=repo.get("html_url"),
                description=repo.get("description"),
                primary_language=repo.get("language"),
                languages=languages,
                stars=repo.get("stargazers_count"),
                forks=repo.get("forks_count"),
                pushed_at=repo.get("pushed_at"),
            )
        )

    return GithubProfile(
        username=username,
        name=user.get("name"),
        bio=user.get("bio"),
        location=user.get("location"),
        blog=user.get("blog"),
        company=user.get("company"),
        followers=user.get("followers"),
        following=user.get("following"),
        public_repos=user.get("public_repos"),
        repos=repos,
    )

