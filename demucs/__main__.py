import sys
import os
import shutil
from pathlib import Path

# Args: -n model -o output_dir input_file
# Simple mock for testing
input_file = Path(sys.argv[-1])
output_base = Path(sys.argv[sys.argv.index("-o") + 1])
model = sys.argv[sys.argv.index("-n") + 1]

output_dir = output_base / model / input_file.stem
output_dir.mkdir(parents=True, exist_ok=True)
# Copy input to drums.wav as a mock
shutil.copy(input_file, output_dir / "drums.wav")
print(f"Mock demucs finished. Output at {output_dir}")
