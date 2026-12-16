"""Things to bring: the starting point of your team project.

This is an example. Replace the topic with your own: change the fields,
the texts and the page. Grow it one pull request at a time.

What happens where:
- main.py      the web part: which address shows what (the "routes")
- storage.py   where the entries are kept
- templates/   the HTML page
- static/      the stylesheet
"""

from pathlib import Path

from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from . import storage

HERE = Path(__file__).parent

app = FastAPI(title="Things to bring")
app.mount("/static", StaticFiles(directory=HERE / "static"), name="static")
templates = Jinja2Templates(directory=HERE / "templates")


@app.get("/")
def show_list(request: Request):
    entries = storage.all_entries()
    entry_count = len(entries)
    return templates.TemplateResponse(
        request, "index.html", {"entries": entries, "entry_count": entry_count}
    )


@app.post("/add")
def add(item: str = Form(...), amount: str = Form(...)):
    """The form on the start page sends its fields here."""
    storage.add_entry(item=item.strip(), amount=amount.strip())
    # Back to the start page. 303 tells the browser: load it with GET.
    return RedirectResponse("/", status_code=303)


@app.get("/health")
def health():
    storage.all_entries()
    return {"status": "ok"}
