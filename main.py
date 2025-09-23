import subprocess
import os

def clear_files():
    # Clear the log files before starting
    open('realtimeSTT_log.txt', 'w').close()
    open('READ.txt', 'w').close()
    print("Cleared log files...")

def main():
    clear_files()
    
    print("Starting all components...")
    
    # Start all processes in the background
    processes = [
        subprocess.Popen(['python', 'speech.py']),
        subprocess.Popen(['python', 'translate.py']),
        subprocess.Popen(['python', 'ReadOutLoud.py'])
    ]
    
    print("\nAll services are running!")
    print("Speak clearly into your microphone...")
    print("Press Ctrl+C to stop all services")
    
    try:
        # Wait for any process to finish (usually won't happen unless there's an error)
        for process in processes:
            process.wait()
    except KeyboardInterrupt:
        print("\nStopping all services...")
        # Terminate all processes
        for process in processes:
            process.terminate()
            process.wait()
        
        print("All services stopped.")

if __name__ == "__main__":
    main()