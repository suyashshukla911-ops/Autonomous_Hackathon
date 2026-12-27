# Document Classifier & Discrepancy Detector

I built this solo for Problem Statement 4 at the Autonomous Hacks Online Agentic Hackathon. The project placed in the top 40 of 700.

The Python prototype compares short document summaries, flags potential mismatches and explains a rule-based alignment score. It does not train a classifier or measure prediction accuracy.

## Run the sample

Use Python 3.10 or later from the repository root.

~~~sh
python -m venv .venv
~~~

Activate the environment with .venv\Scripts\Activate.ps1 in PowerShell or source .venv/bin/activate in Bash. Then run the following commands.

~~~sh
python -m pip install -r requirements.txt
python main.py
~~~

The entry point resolves sample1.pdf, sample2.pdf and sample3.pdf relative to main.py. All five helper modules live beside it. No uploads folder, API key or external model is required.

With the bundled files, the third PDF has no extractable text. The program flags its two pairwise comparisons and returns 40% alignment. This demonstrates the missing-content rule. It does not prove that the underlying documents contradict each other.

## Try other documents

Replace the documents list in main.py with paths to three to five local files. Keep filenames and capitalization intact. Use PDFs with selectable text or PNG and JPEG images. Image input also needs the Tesseract executable on PATH. For scanned PDFs, convert pages to images first.

## How it works

1. pdfplumber reads PDF text. Pillow and pytesseract handle image files.
2. The summarizer normalizes whitespace and keeps up to five sentences per document.
3. The discrepancy module compares each pair for missing text, a length difference greater than 300 characters or limited word overlap.
4. The score starts at 100. Each flag subtracts 20 points. No shared nonempty passage subtracts another 20. The result is bounded between 0 and 100.

These checks can miss conflicting numbers or equivalent wording. Review the original documents before relying on the output.

[Watch the recorded demo](Autonomous%20Hackathon.mp4)
