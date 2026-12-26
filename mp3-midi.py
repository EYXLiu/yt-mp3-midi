import os
from basic_pitch.inference import predict_and_save, Model
from basic_pitch import build_icassp_2022_model_path, FilenameSuffix
from basic_pitch import ICASSP_2022_MODEL_PATH
from dotenv import load_dotenv

load_dotenv()

DOWNLOAD_DIR = "downloads"
OUTPUT_DIR = "midi"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

filename = os.getenv("FILENAME")
input_file = os.path.join(DOWNLOAD_DIR, filename)

model_path = build_icassp_2022_model_path(FilenameSuffix.coreml)
model = Model(model_path)

predict_and_save(
    [input_file],
    OUTPUT_DIR,
    save_midi=True,
    sonify_midi=False,
    save_model_outputs=False,
    save_notes=False,
    model_or_model_path=model
)

print(f"Successfully converted {filename}!")
