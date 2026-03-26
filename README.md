# CVBot

Generate a **job-tailored CV** and **motivation letter** from:
- your LinkedIn content (paste text or export PDF)
- your GitHub profile + repos (via GitHub API)
- a job posting (paste text or provide a URL)

This project is designed to be **facts-forward**: it first builds a structured candidate profile from the inputs, then writes documents using that profile (reducing hallucinations).

## Quickstart (Windows / PowerShell)

1) Create a venv and install deps

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

2) Configure environment

```bash
copy .env.example .env
```

Edit `.env` and set at least:
- `OPENAI_API_KEY`

Optional:
- `GITHUB_TOKEN` (recommended to avoid rate limits)

3) Run

### Option A: Provide everything as text files (recommended)

Put inputs in `./inputs/`:
- `inputs/linkedin.txt` (paste LinkedIn “About”, experience, projects, etc.)
- `inputs/job.txt` (paste the job posting)

Then:

```bash
python -m cvbot.cli ^
  --linkedin inputs/linkedin.txt ^
  --job inputs/job.txt ^
  --github-username YOUR_GITHUB
```

Outputs are written to `./outputs/`:
- `outputs/CV.md`
- `outputs/MotivationLetter.md`
- `outputs/profile.json` (the extracted structured facts used for generation)

### Option B: Use a job URL

```bash
python -m cvbot.cli ^
  --linkedin inputs/linkedin.txt ^
  --job-url "https://company.com/jobs/123" ^
  --github-username YOUR_GITHUB
```

## Notes / Safety

- LinkedIn does not provide a stable public API for profile scraping; this tool expects **your own exported content** (PDF/text) or text you paste.
- GitHub data is fetched from the public API. Private repos aren’t accessible unless you use a token with permission and the API endpoints allow it.

## Roadmap

- DOCX export for the CV/letter
- Multi-language output
- “Evidence citations” (which source line supported each bullet)

