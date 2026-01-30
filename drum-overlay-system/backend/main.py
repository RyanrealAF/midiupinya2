from fastapi import FastAPI, UploadFile, File
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from separation_pipeline import separate_for_overlay, OUTPUT_BASE
import shutil
from pathlib import Path

app = FastAPI()

# Enable CORS for frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure output directory exists
OUTPUT_BASE.mkdir(exist_ok=True)

# Serve separated files
app.mount("/outputs", StaticFiles(directory=str(OUTPUT_BASE)), name="outputs")

@app.post("/separate")
async def separate_audio(file: UploadFile = File(...)):
    temp_path = Path("temp_audio") / file.filename
    temp_path.parent.mkdir(exist_ok=True)

    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = separate_for_overlay(temp_path)
    
    # Construct public URL for MIDI
    midi_path = result['midi_path']
    midi_url = None
    if midi_path and midi_path.exists():
        midi_rel_path = midi_path.relative_to(OUTPUT_BASE)
        midi_url = f"http://127.0.0.1:8000/outputs/{midi_rel_path}"

    return {
        "track_id": result["track_id"],
        "manifest": str(result["manifest_path"]),
        "drum_stem": str(result["drum_stem"]),
        "drum_data": result["drum_data"],
        "midi_url": midi_url
    }
