"""Builds a semi-monthly Avahi invoice docx from a previous invoice docx.

The template's text is split across many Word runs, so each target paragraph
is rewritten as a whole: the new text goes in the first run and the other
runs are emptied, which keeps the first run's formatting.

Usage:
    python3 -I make_invoice.py --template T.docx --year 2026 --month 12 \
        --half first --out-dir DIR

Prints a JSON object with the generated paths, invoice number, date and the
email subject/body text.
"""

from __future__ import annotations

import argparse
import calendar
from collections.abc import Callable
import datetime
import json
import os
import re
import zipfile

_PARAGRAPH_RE = re.compile(r"<w:p[ >].*?</w:p>", re.DOTALL)
_TEXT_RE = re.compile(r"(<w:t(?: [^>]*)?>)([^<]*)(</w:t>)")
_PREFIX_RE = {
    "number": re.compile(r"^(\s*invoice\s*#)\d{6}(\s*)$", re.IGNORECASE),
    "date": re.compile(r"^(\s*date:\s*)\d{2}-\d{2}-\d{4}(\s*)$", re.IGNORECASE),
    "service": re.compile(r"^(\s*Service date\s+).*?(\s*)$"),
}


def ordinal(day: int) -> str:
    """Returns the day with its English ordinal suffix, e.g. 1 -> '1st'."""
    suffix = (
        "th"
        if 10 <= day % 100 <= 20
        else {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")
    )
    return f"{day}{suffix}"


def period_bounds(
    year: int, month: int, half: str
) -> tuple[datetime.date, datetime.date]:
    """Returns the first and last day of the invoiced half-month.

    Args:
        year: Four-digit year.
        month: Month number 1-12.
        half: 'first' (1st-15th) or 'second' (16th-end of month).

    Raises:
        ValueError: If half is not 'first' or 'second'.
    """
    last_day = calendar.monthrange(year, month)[1]
    bounds = {
        "first": (1, 15),
        "second": (16, last_day),
    }
    if half not in bounds:
        raise ValueError(f"half must be 'first' or 'second', got {half!r}")
    start, end = bounds[half]
    return datetime.date(year, month, start), datetime.date(year, month, end)


def describe(start: datetime.date, end: datetime.date) -> dict[str, str]:
    """Returns every text value derived from the period (pure)."""
    month = start.strftime("%B")
    service = (
        f"{month} {ordinal(start.day)} to {month} {ordinal(end.day)}, "
        f"{end.year}"
    )
    subject = (
        f"Invoice {month} 1st to 15th"
        if start.day == 1
        else f"Invoice {month} 16 to {end.day} {end.year}"
    )
    return {
        "number": end.strftime("%m%d%y"),
        "date": end.strftime("%m-%d-%Y"),
        "service": service,
        "subject": subject,
        "body": (
            "Dear Monica,\n"
            f"Please find attached the invoice corresponding to {service}\n"
            "Best regards,"
        ),
        "basename": (
            f"cardoso_Invoice {end.strftime('%b').lower()}"
            f"{end.strftime('%y')}_{1 if start.day == 1 else 2}"
        ),
    }


def _rewrite_runs(paragraph: str, new_text: str) -> str:
    """Puts new_text in the first <w:t> of a paragraph and blanks the rest."""
    seen = []

    def swap(match: re.Match) -> str:
        seen.append(1)
        open_tag, _, close_tag = match.groups()
        if len(seen) > 1:
            return f"{open_tag}{close_tag}"
        open_tag = re.sub(r"\s+xml:space=\"[^\"]*\"", "", open_tag)
        open_tag = open_tag.replace("<w:t", '<w:t xml:space="preserve"', 1)
        return f"{open_tag}{new_text}{close_tag}"

    return _TEXT_RE.sub(swap, paragraph)


def _paragraph_text(paragraph: str) -> str:
    return "".join(m.group(2) for m in _TEXT_RE.finditer(paragraph))


def update_document_xml(xml: str, values: dict[str, str]) -> str:
    """Rewrites the invoice number, date and service paragraphs.

    Raises:
        ValueError: If any of the three paragraphs is not found exactly once.
    """
    replacers: dict[str, Callable[[re.Match], str]] = {
        "number": lambda m: f"{m.group(1)}{values['number']}{m.group(2)}",
        "date": lambda m: f"{m.group(1)}{values['date']}{m.group(2)}",
        "service": lambda m: f"{m.group(1)}{values['service']}{m.group(2)}",
    }
    hits = {key: 0 for key in replacers}

    def fix(match: re.Match) -> str:
        paragraph = match.group(0)
        text = _paragraph_text(paragraph)
        for key, pattern in _PREFIX_RE.items():
            found = pattern.match(text)
            if found:
                hits[key] += 1
                return _rewrite_runs(paragraph, replacers[key](found))
        return paragraph

    updated = _PARAGRAPH_RE.sub(fix, xml)
    missing = [key for key, count in hits.items() if count != 1]
    if missing:
        raise ValueError(f"Template paragraphs not found once: {missing}")
    return updated


def write_docx(template: str, out_path: str, values: dict[str, str]) -> None:
    """Copies template to out_path with the invoice paragraphs updated."""
    with (
        zipfile.ZipFile(template) as src,
        zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as dst,
    ):
        for item in src.infolist():
            data = src.read(item.filename)
            if item.filename == "word/document.xml":
                data = update_document_xml(data.decode("utf8"), values).encode(
                    "utf8"
                )
            dst.writestr(item, data)


def main() -> None:
    """Parses arguments, writes the docx and prints a JSON summary."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--template", required=True)
    parser.add_argument("--year", type=int, required=True)
    parser.add_argument("--month", type=int, required=True)
    parser.add_argument("--half", choices=["first", "second"], required=True)
    parser.add_argument("--out-dir", required=True)
    args = parser.parse_args()

    start, end = period_bounds(args.year, args.month, args.half)
    values = describe(start, end)
    out_path = os.path.join(args.out_dir, values["basename"] + ".docx")
    if os.path.exists(out_path):
        raise FileExistsError(f"Refusing to overwrite {out_path}")
    write_docx(args.template, out_path, values)
    print(json.dumps({**values, "docx": out_path}, indent=2))


if __name__ == "__main__":
    main()
