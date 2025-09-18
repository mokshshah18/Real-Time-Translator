from RealtimeSTT import AudioToTextRecorder
import time
import os

logfile = "realtimeSTT_log.txt"

def process_text(text):
    print(text)
    # Append recognized text to logfile
    with open(logfile, "a", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == '__main__':
    print("Wait until it says 'speak now'")
    recorder = AudioToTextRecorder()

    while True:
        recorder.text(process_text)
