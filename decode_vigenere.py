import os
import string

# CONFIG
KEY_LENGTH = 12
CYPHERTEXT_FILE = "cyphertext_vigenere.txt"
FOLDER = f"key-length-{KEY_LENGTH}"
RAW_PATH = f"{FOLDER}/raw"
FREQUENCY_ANALYSIS_PATH = f"{FOLDER}/frequency_analysis"

def frequency_analysis(text):
    letter_count = { char: 0 for char in string.ascii_lowercase }
    
    for ch in text.lower():
        if ch.isalpha():
            letter_count[ch] += 1

    return letter_count

def main():
    # PREPROCESS
    with open(CYPHERTEXT_FILE, "r", encoding = "utf-8") as f:
        content = f.read()
    content = content.replace(" ", "").replace("\n", "")

    # SEPARATE INTO GROUPS (KASISKI EXAMINATION)
    groups = [content[i::KEY_LENGTH] for i in range(KEY_LENGTH)]
    os.makedirs(RAW_PATH, exist_ok = True)
    for i in range(KEY_LENGTH):
        with open(f"{RAW_PATH}/group-{i}.txt", "w", encoding = "utf-8") as f:
            f.write(groups[i])

    # FREQUENCY ANALYSIS
    os.makedirs(FREQUENCY_ANALYSIS_PATH, exist_ok = True)
    for i in range(KEY_LENGTH):
        with open(f"{FREQUENCY_ANALYSIS_PATH}/group-{i}.txt", "w", encoding = "utf-8") as f:
            text = groups[i]
            letter_count = frequency_analysis(text)
            
            sorted_items = sorted(
                letter_count.items(),
                key = lambda item: item[1] / len(text),
                reverse = True
            )

            for key, count in sorted_items:
                percentage = count / len(text) * 100
                f.write(f"{key.upper()}: {count} ({percentage:.2f}%)\n")

if __name__ == "__main__":
    main()
