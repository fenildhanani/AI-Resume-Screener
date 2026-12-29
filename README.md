# AI Resume Screener

A command-line tool that uses Claude to automatically screen and rank candidate
resumes against a job description — built to show how an LLM can turn a slow,
subjective part of hiring (reading dozens of PDFs) into a fast, consistent,
explainable first pass.

Give it a folder of resume PDFs and a job description, and it returns a ranked
shortlist with a score, a short rationale, and the specific strengths and gaps
for every candidate.

## Why I built this

Early-stage resume screening is repetitive and inconsistent — two reviewers
often reach different conclusions from the same stack of resumes. This project
explores using Claude as a structured, auditable first-pass filter: every
score comes with a plain-English justification, not just a number, so a human
reviewer can sanity-check the model's reasoning before moving a candidate
forward.

## How it works

1. **Extract** — reads the text layer out of each resume PDF with `pypdf`.
2. **Evaluate** — sends the resume text and job description to Claude with a
   structured prompt, asking for a 0–100 match score plus a summary,
   strengths, and gaps as JSON.
3. **Parallelize** — scores multiple resumes concurrently with a thread pool
   so a batch of resumes doesn't mean a long sequential wait.
4. **Rank & export** — sorts all successfully scored candidates best-to-worst
   and writes everything to a CSV, with any unreadable resumes (e.g.
   scanned/image-only PDFs) called out separately instead of silently
   dropped.

## Tech stack

- **Python 3** — core application logic
- **Anthropic API (Claude)** — resume-to-job-description evaluation
- **pypdf** — PDF text extraction
- **concurrent.futures** — parallel scoring for throughput
- **CSV** — portable, spreadsheet-ready output

## Setup

```
pip install -r requirements.txt
```

Set your Anthropic API key:

```
# PowerShell
$env:ANTHROPIC_API_KEY = "sk-ant-..."

# bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

## Usage

```
python screener.py --job job_description.txt --resumes ./resumes
```

### Options

| Flag | Description | Default |
|---|---|---|
| `--job` | Path to a text file with the job description | required |
| `--resumes` | Folder containing resume PDFs | required |
| `--output` | Where to write the ranked CSV | `results.csv` |
| `--model` | Claude model to use | `claude-sonnet-5-5` |
| `--workers` | Resumes to score in parallel | `4` |

## Output

`results.csv` lists candidates ranked best-to-worst, with columns:
`rank, filename, score, summary, strengths, gaps`.

Resumes that fail to parse (e.g. scanned/image-only PDFs with no extractable
text) are listed separately at the bottom with an error instead of a score.

## Notes & limitations

- Only text-based PDFs are supported; scanned resumes without a text layer
  will need OCR before they can be scored.
- Each resume costs one Claude API call; large batches will incur
  proportional API usage.
- Scores are a first-pass signal meant to assist a human reviewer, not an
  automated hire/reject decision.

## Possible next steps

- OCR fallback for scanned/image-only resumes
- Web UI for uploading resumes and viewing ranked results
- Configurable scoring rubric per role/department

## Other files

- `improve_resume.py` — standalone script that generates a sample improved
  resume in `.docx`, `.pdf`, and `.txt` formats. Requires `python-docx` and
  `reportlab` (not in `requirements.txt`, since it's unrelated to the
  screener itself).

## Author

Fenil Dhanani
