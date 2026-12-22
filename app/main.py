from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from . import store
from .classify import classify

app = FastAPI(title="Council Reports")


class Report(BaseModel):
    text: str
    ward: str


@app.get("/", response_class=HTMLResponse)
def home():
    return (Path(__file__).parent / "static" / "index.html").read_text()


@app.post("/reports")
def create(rep: Report):
    if len(rep.text.strip()) < 5 or not rep.ward.strip():
        raise HTTPException(400, "describe the problem and give a ward")
    r = classify(rep.text)
    return {"id": store.add(rep.text, rep.ward.strip(), r), **r}


@app.get("/reports")
def list_reports():
    return store.all_reports()


@app.get("/hotspots")
def hotspots():
    return store.hotspots()


@app.get("/health")
def health():
    return {"ok": True}
