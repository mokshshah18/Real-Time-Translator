import os
import ollama
import time

def translate_log_to_english():
    # Define the input and output file names
    logfile = "realtimeSTT_log.txt"
    output_file = "realtimeTranslate.txt"
    
    # Check if the log file exists
    if not os.path.exists(logfile):
        print(f"Log file {logfile} does not exist.")
        return
    
    # Open the log file and output file
    with open(logfile, 'r', encoding='utf-8') as log, open(output_file, 'w', encoding='utf-8') as output:
        for line in log:
            line = line.strip()
            if line:  # Skip empty lines
                # Use Ollama to translate the line into English
                response = ollama.translate(line, target_language="en")
                translated_text = response.get("translation", "")
                
                # Write the translated text to the output file
                output.write(translated_text + '\n')
                print(f"Translated: {line} -> {translated_text}")

    print(f"Translation completed. Output written to {output_file}")

def translate_continuous(input_file="realtimeSTT_log.txt", output_file="READ.txt", delay=0.5):
    """
    Continuously monitors input file and translates new content to English
    Can be tested independently
    """
    print(f"Starting continuous translation from {input_file} to {output_file}")
    last_position = 0

    try:
        while True:
            if os.path.exists(input_file) and os.path.getsize(input_file) > last_position:
                with open(input_file, 'r', encoding='utf-8') as f:
                    f.seek(last_position)
                    new_text = f.read()
                    last_position = f.tell()

                # Split new text into lines and translate each non-empty line
                for line in new_text.splitlines():
                    if line.strip():
                        response = ollama.chat(model='llama3.2', messages=[
                            {'role': 'system', 'content': 'You are a translator. Translate the following text to English(DO NOT ADD ANY ADDITIONAL TEXT OTHER THAN JUST THE TRANSLATION):'},
                            {'role': 'user', 'content': line}
                        ])
                        translated_text = response['message']['content']
                        
                        print(f"Original: {line.strip()}")
                        print(f"Translated: {translated_text}")
                        
                        with open(output_file, 'a', encoding='utf-8') as out:
                            out.write(translated_text + '\n')

            time.sleep(delay)
    except KeyboardInterrupt:
        print("\nStopped translation.")

def test_translate_text(text="Bonjour! Comment ça va?"):
    """
    Test function that translates a single piece of text
    """
    print(f"Testing translation of: {text}")
    response = ollama.chat(model='llama3.2', messages=[
        {'role': 'system', 'content': 'You are a translator. Translate the following text to English(DO NOT ADD ANY ADDITIONAL TEXT OTHER THAN JUST THE TRANSLATION):'},
        {'role': 'user', 'content': text}
    ])
    translated = response['message']['content']
    print(f"Translation: {translated}")
    return translated

if __name__ == "__main__":
    # You can comment/uncomment these functions to test them individually
    translate_continuous()
    #test_translate_text()
