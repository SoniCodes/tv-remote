import subprocess
from fastapi import FastAPI, HTTPException

app = FastAPI()

SITES = {
    "youtube": "https://www.youtube.com",
    "netflix": "https://www.netflix.com",
    "fmhy": "https://www.fmhy.net",
}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/open/{site}")
def open_site(site: str):
    if site not in SITES:
        raise HTTPException(status_code=404, detail="unknown site")
    subprocess.run(["open", SITES[site]], check=True)
    return {"opened": site}
