# AI Resume Screener

Ranks resumes in a folder against a job description using Claude, and writes the
ranked results to a CSV file.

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

## Notes

- Only text-based PDFs are supported; scanned resumes without a text layer
  will need OCR before they can be scored.
- Each resume costs one Claude API call; large batches will incur
  proportional API usage.
