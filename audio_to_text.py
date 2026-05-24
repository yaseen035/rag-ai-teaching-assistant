import whisper
import json
import os
model = whisper.load_model("large")

lst = os.listdir('scholarships_audios')
for ls in lst:
  chunk = []
  result = model.transcribe(audio = f"scholarships_audios/{ls}", task = 'translate')
  with open(f'transcripts/{ls.split(".mp3")[0]}.json', 'w') as f:
    json.dump(result, f)