#!/usr/bin/env python3
"""AI Resume Screener: rank resumes in a folder against a job description using Claude."""

import argparse
import concurrent.futures
import csv
import json
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from anthropic import Anthropic
from pypdf import PdfReader

DEFAULT_MODEL = "claude-sonnet-5-5"

SYSTEM_PROMPT = (
    "You are an expert technical recruiter. You evaluate how well a candidate's resume "
    "matches a given job description. Be objective and consistent. Respond with JSON only, "
    "no prose outside the JSON object."
)

USER_PROMPT_TEMPLATE = """\
Job description:
<job_description>
{job_description}
</job_description>

Candidate resume:
<resume>
{resume_text}
</resume>

Score how well this candidate matches the job description, from 0 to 100, where 100 is a
perfect match on required skills, experience level, and responsibilities, and 0 is
completely unrelated.

Respond with a single JSON object with exactly these keys:
{{
  "score": <integer 0-100>,
  "summary": "<one or two sentence overall assessment>",
  "strengths": ["<key matching qualification>", ...],
  "gaps": ["<key missing or weak qualification>", ...]
}}
"""


@dataclass
class ResumeResult:
    filename: str
    score: int | None
    summary: str
    strengths: list[str]
    gaps: list[str]
    error: str | None = None


def extract_text_from_pdf(path: Path) -> str:
    reader = PdfReader(str(path))
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages).strip()


def parse_json_response(text: str) -> dict:
    text = text.strip()
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError(f"No JSON object found in response: {text[:200]}")
    return json.loads(match.group(0))


def score_resume(
    client: Anthropic, model: str, job_description: str, pdf_path: Path
) -> ResumeResult:
    try:
        resume_text = extract_text_from_pdf(pdf_path)
    except Exception as exc:
        return ResumeResult(pdf_path.name, None, "", [], [], error=f"Could not read PDF: {exc}")

    if not resume_text:
        return ResumeResult(
            pdf_path.name, None, "", [], [], error="No extractable text (scanned/image PDF?)"
        )

    prompt = USER_PROMPT_TEMPLATE.format(job_description=job_description, resume_text=resume_text)

    try:
        response = client.messages.create(
            model=model,
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": prompt}],
        )
        raw_text = "".join(block.text for block in response.content if block.type == "text")
        data = parse_json_response(raw_text)
        return ResumeResult(
            filename=pdf_path.name,
            score=int(data["score"]),
            summary=data.get("summary", ""),
            strengths=data.get("strengths", []),
            gaps=data.get("gaps", []),
        )
    except Exception as exc:
        return ResumeResult(pdf_path.name, None, "", [], [], error=str(exc))


def main() -> int:
    parser = argparse.ArgumentParser(description="Rank resumes against a job description using Claude.")
    parser.add_argument("--job", required=True, help="Path to a text file containing the job description.")
    parser.add_argument("--resumes", required=True, help="Path to a folder containing resume PDFs.")
    parser.add_argument("--output", default="results.csv", help="Path to write the ranked CSV (default: results.csv).")
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"Claude model to use (default: {DEFAULT_MODEL}).")
    parser.add_argument("--workers", type=int, default=4, help="Number of resumes to score in parallel (default: 4).")
    args = parser.parse_args()

    job_path = Path(args.job)
    resumes_dir = Path(args.resumes)

    if not job_path.is_file():
        print(f"Job description file not found: {job_path}", file=sys.stderr)
        return 1
    if not resumes_dir.is_dir():
        print(f"Resumes folder not found: {resumes_dir}", file=sys.stderr)
        return 1

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("ANTHROPIC_API_KEY environment variable is not set.", file=sys.stderr)
        return 1

    job_description = job_path.read_text(encoding="utf-8").strip()
    pdf_paths = sorted(resumes_dir.glob("*.pdf"))

    if not pdf_paths:
        print(f"No PDF files found in {resumes_dir}", file=sys.stderr)
        return 1

    client = Anthropic(api_key=api_key)
    results: list[ResumeResult] = []

    print(f"Scoring {len(pdf_paths)} resume(s) against {job_path.name} using {args.model}...")

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {
            pool.submit(score_resume, client, args.model, job_description, pdf_path): pdf_path
            for pdf_path in pdf_paths
        }
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            results.append(result)
            if result.error:
                print(f"  [skip] {result.filename}: {result.error}")
            else:
                print(f"  [ok]   {result.filename}: {result.score}")

    scored = [r for r in results if r.error is None]
    failed = [r for r in results if r.error is not None]
    scored.sort(key=lambda r: r.score, reverse=True)

    with open(args.output, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["rank", "filename", "score", "summary", "strengths", "gaps"])
        for rank, r in enumerate(scored, start=1):
            writer.writerow(
                [rank, r.filename, r.score, r.summary, "; ".join(r.strengths), "; ".join(r.gaps)]
            )
        for r in failed:
            writer.writerow(["-", r.filename, "ERROR", r.error, "", ""])

    print(f"\nRanked {len(scored)} resume(s). Results written to {args.output}")
    if failed:
        print(f"{len(failed)} resume(s) could not be scored (see {args.output} for details).")

    print("\nTop candidates:")
    for rank, r in enumerate(scored[:5], start=1):
        print(f"  {rank}. {r.filename} - {r.score}/100 - {r.summary}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
