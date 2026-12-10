import os
import secrets
import subprocess

from fastapi import Depends, FastAPI, Header, HTTPException

TOKEN = os.environ["TV_REMOTE_TOKEN"]

def require_token(authorization: str = Header(default="")):
    if not secrets.compare_digest(authorization, f"Bearer {TOKEN}"):
        raise HTTPException(status_code=401, detail="bad or missing token")

    
app = FastAPI(dependencies=[Depends(require_token)])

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

@app.post("/volume/{level}")
def set_volume(level: int):
    if level < 0 or level > 100:
        raise HTTPException(status_code=400, detail="level must be 0-100")
    subprocess.run(["osascript", "-e", f"set volume output volume {level}"], check=True)
    return {"volume": level}

@app.post("/screen/off")
def screen_off():
    subprocess.run(["pmset", "displaysleepnow"], check=True)
    return {"screen": "off"}

@app.post("/screen/on")
def screen_on():
    subprocess.run(["caffeinate", "-u", "-t", "1"], check=True)
    return {"screen": "on"}
