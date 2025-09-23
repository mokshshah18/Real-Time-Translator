# Real-Time Speech-to-Text, Translation, and Read-Out-Loud System

## By Moksh Shah
Youtube video:
https://www.youtube.com/watch?v=u-Lz-9TuRAQ&t=6s

## Overview
This project is a real-time speech processing system that:
1. Converts speech to text using `speech.py`.
2. Translates the text to another language using `translate.py`.
3. Reads the translated text out loud using `ReadOutLoud.py`.

### Quick Start
The easiest way to run the system is using the main script:
```bash
python main.py
```
This will automatically:
- Clear previous log files
- Start all components in the correct order
- Handle process management
- Allow easy termination with Ctrl+C

### Manual Run (Alternative Method - slightly faster)
If you need to run components separately, you can open three separate terminals and execute the scripts in the following order:

1. **Terminal 1**: Start the speech-to-text process:
   ```bash
   python speech.py
   ```
   Speak slowly and clearly. The recognized text will be written to `realtimeSTT_log.txt`.

2. **Terminal 2**: Start the translation process:
   ```bash
   python translate.py
   ```
   This script reads the text from `realtimeSTT_log.txt`, translates it, and writes the output to `READ.txt`.

3. **Terminal 3**: Start the read-out-loud process:
   ```bash
   python ReadOutLoud.py
   ```
   This script reads the translated text from `READ.txt` and speaks it out loud.

### Changing the Output Language
To change the output language, edit the `translate.py` script and modify the language prompt to your desired language.

### Alternative Library: listen.py
The `listen.py` script is an alternative implementation for speech-to-text functionality. It uses the `speech_recognition` library to capture and process audio input. While it achieves similar results, it is a standalone script and does not integrate with the translation and read-out-loud components.

### Notes
After every session, make sure to clear out the contents of `realtimeSTT_log.txt` and `READ.txt` by literally deleting everything in it (save as a backup if you want for your personal use).

Make sure you have ollama3.2 running in the background, you will have to download this externally.

Tested and developed on MacOS with English as input and French as output.

Expect some errors if input was not clearly detected.

Delay is about 1 second; however, delay depends on how long your sentence is.

### Goals
1. Update the files to use C to increase speed.
2. Use threading to allow for faster, more continuous speech.
3. Use a better model like Whisper to make it easier to detect input language.
