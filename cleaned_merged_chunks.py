import json
import os

n = 5
for filename in sorted(os.listdir("transcripts")):
    file_path = os.path.join("transcripts", filename)
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    video_no = filename.split(". ")[0]
    video_title = filename.split(". ")[1][: -5]
    
    new_chunks = []
    no_of_groups = (len(data["segments"]) // n) +1
    for i in range(no_of_groups):
        start = i*n
        end = min((i+1) * n, len(data["segments"]))

        group_chunks = data["segments"][start: end]
        new_chunks.append({
            "video_no": video_no,
            "video_title": video_title,
            "start": group_chunks[0]["start"],
            "end": group_chunks[-1]["end"],
            "text": " ".join([c["text"] for c in group_chunks])
        })

        # Save it into new folder
        os.makedirs("cleaned_merged_chunks", exist_ok=True)
        with open(os.path.join("cleaned_merged_chunks", filename), "w", encoding="utf-8") as json_file:
            json.dump(new_chunks, json_file, indent=4)
