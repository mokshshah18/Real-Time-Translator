import os
import time

def read_file_aloud(input_file="READ.txt", delay=0.5):
    """
    Reads text from the input file and speaks it using system TTS
    Can be tested independently
    """
    if not os.path.exists(input_file):
        print(f"File {input_file} does not exist.")
        return

    print(f"Reading from {input_file}")
    last_position = 0

    try:
        while True:
            if os.path.getsize(input_file) > last_position:
                with open(input_file, 'r', encoding='utf-8') as f:
                    f.seek(last_position)
                    new_text = f.read()
                    last_position = f.tell()

                # Split into sentences and speak
                sentences = []
                temp = ""
                for char in new_text:
                    temp += char
                    if char in [".", "?", "!", "\n"]:
                        if temp.strip():
                            sentences.append(temp.strip())
                        temp = ""

                for sentence in sentences:
                    print(f"Speaking: {sentence}")
                    os.system(f'say "{sentence}"')

            time.sleep(delay)

    except KeyboardInterrupt:
        print("\nStopped reading.")

def test_speak_text(text="This is a test of the text to speech system."):
    """
    Test function that speaks a sample text
    """
    print(f"Testing speech with text: {text}")
    os.system(f'say "{text}"')

if __name__ == "__main__":
    # You can comment/uncomment these functions to test them individually
    read_file_aloud()
    # test_speak_text()