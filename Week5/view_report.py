import glob
import os
import webbrowser

out_name = "gruyere_wapiti_report.html"


def find_html_report(out: str) -> str | None:
    if os.path.isfile(out) and out.lower().endswith(".html"):
        return os.path.abspath(out)
    if os.path.isdir(out):
        matches = glob.glob(os.path.join(out, "*.html"))
        if matches:
            matches.sort(key=os.path.getmtime, reverse=True)
            return os.path.abspath(matches[0])
    candidates = glob.glob(out + "*/*.html") + glob.glob(out + "*.html")
    if candidates:
        candidates.sort(key=os.path.getmtime, reverse=True)
        return os.path.abspath(candidates[0])
    return None


report_path = find_html_report(out_name)

if report_path:
    print("Report file found:", report_path)
    webbrowser.open(f"file://{report_path}")
else:
    print(
        "No HTML report found. Check that the scan produced the report and "
        "that 'out_name' matches the -o argument passed to Wapiti."
    )