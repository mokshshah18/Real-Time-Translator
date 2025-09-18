from RealtimeSTT import AudioToTextRecorder
import time
import os

def start_listening(output_file="realtimeSTT_log.txt"):
    """
    Function to start listening and transcribing speech to text
    Can be tested independently by running this file
    """
    def process_text(text):
        print(f"Recognized: {text}")
        with open(output_file, "a", encoding="utf-8") as f:
            f.write(text + "\n")

    print("Starting speech recognition... Speak now!")
    recorder = AudioToTextRecorder()
    try:
        while True:
            recorder.text(process_text)
    except KeyboardInterrupt:
        print("\nStopped listening.")

def test_listen_to_file(duration=10):
    """
    Test function that listens for a specified duration
    """
    print(f"Testing speech recognition for {duration} seconds...")
    start_time = time.time()
    
    def timed_process(text):
        if time.time() - start_time <= duration:
            print(f"Recognized: {text}")
            with open("test_output.txt", "a", encoding="utf-8") as f:
                f.write(text + "\n")
        else:
            raise KeyboardInterrupt

    recorder = AudioToTextRecorder()
    try:
        recorder.text(timed_process)
    except KeyboardInterrupt:
        print("\nTest completed.")

if __name__ == "__main__":
    # You can comment/uncomment these functions to test them individually
    start_listening()
    # test_listen_to_file(10)  # Test for 10 seconds