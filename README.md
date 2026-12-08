# ItemTally

## What this is

An app where users add items with an amount and see them in a list.


## How to run it

### With Docker

Make sure Docker is running, then execute:

```bash
docker run -d --name things -p 8080:8000 leverian17/team-18:v1
```

Then open http://localhost:8080 in your browser.

You can also build the image yourself:

```bash
docker build -t things:dev .
```

### Without Docker

You need Python 3.10 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000 in your browser. Stop it with `Ctrl+C`.

The entries are kept in memory: after a restart the list is empty again.

## Team

| GitHub | Role |
|---|---|
|Pima17|entries and reviews|
|Anlet-afk|Coding|

## How we work


- one branch per issue, named after it: `12-add-entry-form`

- every pull request has "closes #n" and needs one approval from another team member

- the author merges after the approval

- Conflicts are solved on the laptop with `git fetch` and `git merge origin/main`


## Sources

- 2026-12-08: FastAPI documentation, used to understand how the routes and forms work

## Use of AI

- 2026-12-08: Claude, used to explain the Git and GitHub steps (issues, branches, pull requests, conflicts), checked by following the steps ourselves and reading the diff in each pull request

- 2026-12-08: Claude, used to suggest the field names `item` and `amount` and the project name, checked by running the app and reading the changed files