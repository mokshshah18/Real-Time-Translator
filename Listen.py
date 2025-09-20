# from RealtimeSTT import AudioToTextRecorder
# import time
# import os

# def start_listening(output_file="realtimeSTT_log.txt"):
#     """
#     Function to start listening and transcribing speech to text
#     Can be tested independently by running this file
#     """
#     def process_text(text):
#         print(f"Recognized: {text}")
#         with open(output_file, "a", encoding="utf-8") as f:
#             f.write(text + "\n")

#     print("Starting speech recognition... Speak now!")
#     recorder = AudioToTextRecorder()
#     try:
#         while True:
#             recorder.text(process_text)
#     except KeyboardInterrupt:
#         print("\nStopped listening.")

# def test_listen_to_file(duration=10):
#     """
#     Test function that listens for a specified duration
#     """
#     print(f"Testing speech recognition for {duration} seconds...")
#     start_time = time.time()
    
#     def timed_process(text):
#         if time.time() - start_time <= duration:
#             print(f"Recognized: {text}")
#             with open("test_output.txt", "a", encoding="utf-8") as f:
#                 f.write(text + "\n")
#         else:
#             raise KeyboardInterrupt

#     recorder = AudioToTextRecorder()
#     try:
#         recorder.text(timed_process)
#     except KeyboardInterrupt:
#         print("\nTest completed.")

# if __name__ == "__main__":
#     # You can comment/uncomment these functions to test them individually
#     start_listening()
#     # test_listen_to_file(10)  # Test for 10 seconds

import speech_recognition as sr
import time
import os
import threading

def start_listening(output_file="realtimeSTT_log.txt"):
    """
    Function to start listening and transcribing speech to text using macOS
    """
    def process_text(text):
        print(f"Recognized: {text}")
        with open(output_file, "a", encoding="utf-8") as f:
            f.write(text + "\n")

    print("Starting speech recognition... Speak now!")
    print("Press Ctrl+C to stop")
    
    # Initialize recognizer and microphone
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()
    
    # Adjust for ambient noise
    print("Adjusting for ambient noise... Please wait.")
    with microphone as source:
        recognizer.adjust_for_ambient_noise(source, duration=2)
    print("Ready! Start speaking...")
    
    try:
        while True:
            try:
                with microphone as source:
                    # Listen for audio with a timeout
                    audio = recognizer.listen(source, timeout=1, phrase_time_limit=5)
                
                # Try to recognize speech using macOS built-in recognition
                try:
                    # Use Google's service (most reliable)
                    text = recognizer.recognize_google(audio)
                    process_text(text)
                except sr.UnknownValueError:
                    # No speech was detected
                    pass
                except sr.RequestError:
                    # Try offline recognition if Google fails
                    try:
                        text = recognizer.recognize_sphinx(audio)
                        process_text(text)
                    except (sr.UnknownValueError, sr.RequestError):
                        pass
                        
            except sr.WaitTimeoutError:
                # Timeout waiting for speech
                pass
                
    except KeyboardInterrupt:
        print("\nStopped listening.")

def test_listen_to_file(duration=10):
    """
    Test function that listens for a specified duration
    """
    print(f"Testing speech recognition for {duration} seconds...")
    
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()
    
    # Adjust for ambient noise
    with microphone as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
    
    start_time = time.time()
    
    def timed_process(text):
        print(f"Recognized: {text}")
        with open("test_output.txt", "a", encoding="utf-8") as f:
            f.write(text + "\n")
    
    try:
        while time.time() - start_time < duration:
            try:
                with microphone as source:
                    audio = recognizer.listen(source, timeout=1, phrase_time_limit=3)
                
                text = recognizer.recognize_google(audio)
                timed_process(text)
                
            except (sr.UnknownValueError, sr.RequestError, sr.WaitTimeoutError):
                pass
                
    except KeyboardInterrupt:
        pass
    
    print("\nTest completed.")

if __name__ == "__main__":
    # You can comment/uncomment these functions to test them individually
    start_listening()
    # test_listen_to_file(10)  # Test for 10 seconds