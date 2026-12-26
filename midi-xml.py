from music21 import converter
import os
from dotenv import load_dotenv

load_dotenv()

INPUT_DIR = "midi"
OUTPUT_DIR = "xml"
os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

midifile = os.getenv("MIDINAME")
input_file = os.path.join(INPUT_DIR, midifile)
output_file = os.path.join(OUTPUT_DIR, os.path.splitext(midifile)[0] + ".musicxml")

score = converter.parse(input_file)

score.write("musicxml", fp=output_file)

print("Converted MIDI to MusicXML!")