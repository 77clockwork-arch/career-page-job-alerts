"""Looks for the jobs in search.json and opens an issue with the ones that are new since the last time."""
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import date

ACTOR = "https://api.apify.com/v2/acts/77clockwork~career-page-scraper/run-sync-get-dataset-items"


def new_jobs(search):
    ask = urllib.request.Request(ACTOR, json.dumps(search | {"onlyNew": True}).encode(), {
        "Authorization": f"Bearer {os.environ['APIFY_TOKEN']}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(ask, timeout=330) as answer:
            return json.load(answer)
    except urllib.error.HTTPError as e:
        sys.exit(f"Apify answered {e.code}: {e.read().decode()[:500]}")


def plain(text):
    """Job titles come from anywhere, so no markdown from them, and an @ must not ping anybody."""
    return re.sub(r"[\[\]<>`|*_\\\s]+", " ", text or "").replace("@", "@\u200b").strip()


def pay(job):
    low, high = job.get("salaryMin"), job.get("salaryMax")
    if not low and not high:
        return ""
    amount = f"{low:,.0f} to {high:,.0f}" if low and high and low != high else f"{high or low:,.0f}"
    period = job.get("salaryPeriod")
    return " ".join(filter(None, [amount, job.get("salaryCurrency"), period and ("an " if period == "hour" else "a ") + period]))


def line(job):
    about = [plain(job.get("company")), plain(job.get("location")), job.get("workplace"), pay(job)]
    url = job["url"].replace("(", "%28").replace(")", "%29")
    return f"- [{plain(job['title'])}]({url})<br>{', '.join(filter(None, about))}"


def main():
    if not os.environ.get("APIFY_TOKEN"):
        sys.exit("Add your Apify token as a repository secret with the name APIFY_TOKEN.")
    with open("search.json", encoding="utf-8") as file:
        rows = new_jobs(json.load(file))
    for row in rows:
        if "error" in row:
            print(f"{row['input']}: {row['error']}")
    jobs = [row for row in rows if "error" not in row]
    if not jobs:
        print("No new jobs.")
        return
    title = f"{len(jobs)} new job{'s' * (len(jobs) != 1)}, {date.today():%B} {date.today().day}"
    body = "\n".join(map(line, jobs))[:65_000]  # GitHub takes no longer text
    if os.environ.get("GH_TOKEN"):
        subprocess.run(["gh", "issue", "create", "--title", title, "--body-file", "-"], input=body.encode(), check=True)
    else:
        print(title, body, sep="\n")


if __name__ == "__main__":
    main()
