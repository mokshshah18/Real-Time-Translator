import time
import os

def main():
    # find latest realtimeSTT_logs_* file
    files = [f for f in os.listdir(".") if f.startswith("realtimeSTT_logs_")]
    if not files:
        print("No realtimeSTT_logs_* file found.")
        return
    logfile = max(files, key=os.path.getctime)
    print(f"Speaking directly from: {logfile}")

    buffer = ""
    last_pos = 0

    while True:
        with open(logfile, "r", encoding="utf-8") as f:
            f.seek(last_pos)
            new_text = f.read()
            last_pos = f.tell()

        if new_text:
            buffer += new_text

            # Split into full sentences on punctuation
            sentences = []
            temp = ""
            for char in buffer:
                temp += char
                if char in [".", "?", "!"]:
                    sentences.append(temp.strip())
                    temp = ""
            buffer = temp  # leftover partial text

            # Speak sentences
            for sentence in sentences:
                print(f"Speaking: {sentence}")
                os.system(f'say "{sentence}"')

        time.sleep(0.5)

if __name__ == "__main__":
    main()
