# Career page job alerts

Every morning this opens an issue in your repository with the jobs that are new since yesterday, and GitHub emails it to you. It searches the career pages of 15,000 companies on Greenhouse, Lever, Ashby, Personio, Recruitee and Teamtailor.

This is what an issue looks like ([here is a real one](https://github.com/77clockwork-arch/career-page-job-alerts/issues/1)):

> **3 new jobs, December 21**
>
> - [Principal Data Engineer, Data Warehouse](https://job-boards.greenhouse.io/engelhart/jobs/8494505)<br>Engelhart, London, United Kingdom
> - [Analytics Engineer](https://bridgefund.recruitee.com/o/analytics-engineer-5)<br>BridgeFund, Amsterdam, Noord-Holland, Nederland, hybrid, 5,054 to 5,484 EUR a month
> - [Junior Data Engineer](https://codefirstgirls.teamtailor.com/jobs/8906225-junior-data-engineer)<br>Code First Girls, London, United Kingdom, onsite

## Setup

1. Click "Use this template" and create a private repository.
2. Sign up at [Apify](https://apify.com) (the free plan is enough) and copy your API token from Settings, API & Integrations.
3. In your new repository go to Settings, Secrets and variables, Actions, and save the token as `APIFY_TOKEN`.
4. Put your own search into `search.json`.
5. Open the Actions tab, choose "Job alerts" and click "Run workflow" to try it.

From then on it runs by itself at 6:17 UTC. Change the time in `.github/workflows/job-alerts.yml`.

## Your search

```json
{
  "keywords": ["data engineer", "analytics engineer"],
  "locations": ["london", "berlin", "amsterdam"],
  "postedWithinDays": 7,
  "maxJobs": 30
}
```

You can add any of these:

| Field | What it does | Example |
|---|---|---|
| `excludeKeywords` | Skips titles with these words | `["senior", "intern"]` |
| `remoteOnly` | Remote jobs only | `true` |
| `minSalary`, `salaryCurrency` | Lowest yearly pay. Jobs without a salary are left out | `90000`, `"USD"` |
| `companies` | Only these companies, as a website, a job board link or a name | `["ramp.com", "Monzo"]` |
| `excludeCompanies` | Leaves these companies out | `["jobgether"]` |
| `maxJobsPerCompany` | At most this many jobs per company | `3` |

The [input page](https://apify.com/77clockwork/career-page-scraper/input-schema) has the rest.

## Without GitHub Actions

```
APIFY_TOKEN=your_token python alert.py
```

This prints the new jobs instead of opening an issue. Python is all it needs.

## Cost

The search is done by [Career Page Scraper](https://apify.com/77clockwork/career-page-scraper), my program on Apify. It costs $2 per 1,000 jobs, so 30 new jobs a day come to about $1.80 a month. The free plan includes $5 a month.

Days without new jobs cost nothing.
