# Final report

The ACM-format final report (4–6 pages including references, submitted as PDF, due November 30).

| File | What it is |
|---|---|
| `content.py` | **Edit this.** All text, figures, the table, the algorithm, and references. |
| `build_report.py` | Pours `content.py` into the ACM template and exports the PDF through Microsoft Word. |
| `acm_submission_template.docx` | The course's ACM template (unchanged). |
| `figures/` | Screenshots of the app used in the report and the slides. |
| `Felt_and_Fortune_Final_Report.docx` / `.pdf` | Generated output. Submit the PDF. |

## Rebuild

```powershell
python -X utf8 report/build_report.py --layout
```

This prints the word count, any `[placeholders]` still left, the page count, and how full each page is. Keep the report at 6 pages or fewer. If it runs over, cut words rather than shrinking the type.

## Still to fill in

Nothing. Double-check every reference before submitting.
