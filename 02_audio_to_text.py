import whisper
import json
import os
audio= os.listdir("Audio")
model = whisper.load_model("base")
for aud in audio :
    
    result = model.transcribe(
        audio=f"Audio/{aud}",
        language="hi",
        task="translate",
        word_timestamps=False
    )
    tittle = aud

    chunks = []
    
    for segment in result["segments"]:
        chunks.append({
            "start": segment["start"],
            "end": segment["end"],
            "text": segment["text"],
            "tittle":tittle
        })
        chunks_data = {
        "chunks": chunks
            }
        with open(f"jsons/{aud}.json", "w", encoding="utf-8") as f:
            json.dump(chunks_data, f, indent=4, ensure_ascii=False)