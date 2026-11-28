"""ClipFlow rebrand script: replace colors, names, and links across all web/backend files."""
from pathlib import Path

BASE = Path(r"C:\Users\nirma\peakcut")

COLOR_MAP = [
    ("#FF8B33", "#2563EB"),
    ("#F27A1F", "#1D4ED8"),
    ("#A9480A", "#1E40AF"),
    ("#FFF2E8", "#EFF6FF"),
    ("#FFD9BC", "#BFDBFE"),
    ("#2A1A12", "#0F172A"),
    ("#1E1612", "#0F1829"),
    ("#2C221D", "#162032"),
    ("#310001", "#0F1829"),
]

def apply_html(text):
    for old, new in COLOR_MAP:
        text = text.replace(old, new)
        text = text.replace(old.lower(), new.lower())
    text = text.replace("PeakCut", "ClipFlow")
    text = text.replace("peakcut_update_seen", "clipflow_update_seen")
    text = text.replace("peakcut_link", "clipflow_link")
    text = text.replace("peakcut-clips-", "clipflow-clips-")
    return text

def apply_py(text):
    # Only targeted string replacements in Python
    for old, new in COLOR_MAP:
        text = text.replace(old, new)
        text = text.replace(old.lower(), new.lower())
    text = text.replace("PeakCut", "ClipFlow")
    text = text.replace("peakcut-clips-", "clipflow-clips-")
    # URLs
    text = text.replace(
        "https://github.com/haziqahmedqasmi/peakcut",
        "https://github.com/hemantrajput077/clipflow"
    )
    text = text.replace(
        "https://www.instagram.com/haziq.builds/",
        ""
    )
    text = text.replace(
        "haziqahmedqasmi/peakcut",
        "hemantrajput077/clipflow"
    )
    # zip filename
    text = text.replace('"peakcut-clips-', '"clipflow-clips-')
    return text

html_files = [
    "web/index.html",
    "web/landing.html",
    "web/auth.html",
    "web/reset.html",
    "web/legal.html",
    "web/admin.html",
]

py_files = [
    "studio/config.py",
    "studio/updates.py",
    "studio/server.py",
]

for rel in html_files:
    f = BASE / rel
    if f.exists():
        orig = f.read_text(encoding="utf-8")
        new = apply_html(orig)
        if new != orig:
            f.write_text(new, encoding="utf-8")
            print(f"Updated: {rel}")
        else:
            print(f"No changes: {rel}")

for rel in py_files:
    f = BASE / rel
    if f.exists():
        orig = f.read_text(encoding="utf-8")
        new = apply_py(orig)
        if new != orig:
            f.write_text(new, encoding="utf-8")
            print(f"Updated: {rel}")
        else:
            print(f"No changes: {rel}")

print("\nDone.")
