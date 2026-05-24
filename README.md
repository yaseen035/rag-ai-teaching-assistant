# RAG Based AI Teaching Assistant

A small Retrieval-Augmented Generation (RAG) pipeline for scholarship video content from Muhammad Umair Khan YouTube channel's playlist.

Playlist link: https://www.youtube.com/watch?v=H0jDkeAqiXw&list=PLBr9tYg6hzc39nx7Q6Ggf1mfg6w4D_TSU

This project converts scholarship videos into audio, transcribes and translate the speech, groups transcript segments, creates semantic embeddings, performs similarity search for user questions, and builds a prompt for an LLM to answer.

## Project structure

1. `videos_to_audios.py` converts videos in `scholarships_videos/` into MP3 audio files in `scholarships_audios/` using `ffmpeg`
2. `audio_to_text.py` transcribes audio files into JSON transcripts using `whisper`. I used whipser's `large`.
3. `cleaned_merged_chunks.py` filter out useless information and groups transcript segments into larger text chunks for better search
4. `text_to_embeddings.py` creates semantic embeddings for each chunk through `sentence_transformers` model and saves them to `processed_embeddings.parquet`
5. `pulling_top_maching_chunks.py` accepts a user question, finds the most similar chunks, and generates `prompt.txt`
6. `get_response_from_LLM.py` sends the prompt to an LLM via the Google GenAI client and prints the result

## Prerequisites

- Python 3.10+
- `ffmpeg` installed and available on the system path
- A Python environment with required packages

Recommended packages include:

- `whisper (I used Google Colabe to run whisper)` 
- `sentence-transformers`
- `pandas (also install 'pyarrow' for parquet)` 
- `numpy`
- `google-genai`


> Note: This repository does not include a `requirements.txt`, so install packages manually or create one from the scripts. I used Google Colabe to run 'whisper' model.

## Usage

1. Place scholarship videos inside `scholarships_videos/`.
2. Run `videos_to_audios.py` to convert videos to audio files.
   - Output is saved to `scholarships_audios/`.
3. Run `audio_to_text.py` to transcribe audio files into JSON transcripts.
   - Output is saved to `transcripts/`.
4. Run `cleaned_merged_chunks.py` to merge transcript segments into chunk files.
   - Output is saved to `cleaned_merged_chunks/`.
5. Run `text_to_embeddings.py` to generate embeddings and save `processed_embeddings.parquet`.
6. Run `pulling_top_maching_chunks.py` to ask a scholarship question and create `prompt.txt`. 
7. Run `get_response_from_LLM.py` to send the prompt to the LLM and receive the answer.

## Notes

- `cleaned_merged_chunks.py` groups transcript segments in batches of 5.
- `pulling_top_maching_chunks.py` uses cosine similarity to retrieve the most relevant chunks.
