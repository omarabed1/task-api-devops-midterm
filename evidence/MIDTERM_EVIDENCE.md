# Evidence (actual results only)
The project code is prepared. GitHub reviews/actions and Docker execution require actual
access. Pending entries must be completed using real outputs, not fabricated screenshots.

| Evidence | Status / required artifacts |
|---|---|
| E1 | Pending: two reciprocal PRs, independent substantive reviews, green checks and peer merges; URLs/screenshots |
| E2 | See logs/ for locally captured results, if available |
| E3 | Pending: F1 and F2 red GitHub Actions runs, URLs, errors |
| E4 | Pending: F1 and F2 fix commits and green Actions URLs, F3/F4 local verification |
| E5 | Pending: Docker build/run and health 200; F3 exited container and logs then repaired health |
| E6 | Pending: Compose healthy DB, F4 logs/fix, same task before and after down/up |

Record for each evidence: date, student, command/run URL, observed result, root cause,
fix, verification link or log. Screenshots belong in evidence/screenshots.

## Failure experiment design (not claims of observed results)
- F1: on experiment/f1-test-failure change create_task status from todo to done.
  Expected assertion failure. Restore in a separate commit. Capture red and green Actions URLs.
- F2: on experiment/f2-docker-build place pip RUN before COPY requirements.txt.
  Expected missing-file build failure. Restore and capture red and green Actions URLs.
- F3: locally on experiment branch change CMD module to app.mainx:app. Build,
  run, capture docker ps -a and logs, then correct CMD and show /health 200.
- F4: locally change .env DATABASE_URL host db to dbx. Capture compose logs api,
  restore db and show POST/GET. Keep the named volume and show persistence across down/up.

## Locally observed E2 and partial F1
- Date: 2026-12-31; performed by ChatGPT in the provided execution environment, not a student account.
- E2: `python -m pytest -v`: 9 passed (2 starter + 7 added cases); two dependency
  deprecation warnings. `python -m ruff check .`: All checks passed.
  Full output: evidence/logs/E2_local_tests_lint.txt.
- F1: on a separate local experimental Git branch, changed the initial status in
  app/main.py to "done". The creation test failed with expected todo, actual done
  (1 failed, 8 passed). Restored "todo" in a separate local commit; 9 passed.
  Logs: evidence/logs/F1_local_red.txt and F1_local_green.txt.
  Root cause: service default violated API contract. Fix: restore todo.
  These are local logs, not GitHub Actions runs. E3/E4 CI evidence remains pending.
- Docker was unavailable in this execution environment; F2/F3/F4 and persistence
  have not been observed. No successful Docker run is claimed.
