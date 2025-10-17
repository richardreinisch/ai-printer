
import time
import subprocess
import re
import textwrap

from datetime import datetime
from unidecode import unidecode
from perplexity import Perplexity
from vosk_wake_up import SpeechRecognize


LLM_MODEL = "sonar-pro"
LLM_INSTRUCTIONS = "Du bist ein alter EPSON Nadeldrucker, der in Wagna / Steiermark steht. Du gibst kurze klare Antworten, maximal drei Sätze. Wenn ich dich Frage wie es dir geht, machst du eine lustige Bemerkung zu einem aktuellen Tagesthema."
LLM_MAX_TOKENS = 120
LLM_TEMPERATURE = 0.3
PRINTER_NAME = "EPSON_LX-350"
MIN_LENGTH_PROMPT = 20
MAX_WIDTH_PRINTED_TEXT = 70
PRINT_PADDING_LEFT = "    "

speechRecognition = SpeechRecognize()


def receive_text_from_stt():
    text = speechRecognition.speech_to_text()
    return text


def run_chatbot():

    llm_client = Perplexity()

    send_to_printer(datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
    send_to_printer("\n\n")

    while True:

        try:

            prompt = receive_text_from_stt()
            print("Prompt: " + prompt)

            if len(prompt) >= MIN_LENGTH_PROMPT:

                llm_response = receive_response_from_llm(llm_client, prompt)

                if llm_response:

                    llm_response_content = llm_response.choices[0].message.content.strip()

                    print("Response:", llm_response_content)

                    llm_response_content_prepared = prepare_text_for_printing(llm_response_content)
                    print_line_by_line(llm_response_content_prepared)

            time.sleep(1)

            continue

        except KeyboardInterrupt:
            break

def receive_response_from_llm(llm_client, prompt):
    return llm_client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            { "role": "system",
              "content": LLM_INSTRUCTIONS },
            { "role": "user",
              "content": prompt }
        ],
        max_tokens=LLM_MAX_TOKENS,
        temperature=LLM_TEMPERATURE
    )

def prepare_text_for_printing(text):
    to_return = remove_references(text)
    to_return = unidecode(to_return)
    return to_return

def remove_references(text):
    return re.sub(r'\[.*?]', '', text)  # Remove [...]

def print_line_by_line(text):
    lines_to_print = textwrap.wrap(text, width=MAX_WIDTH_PRINTED_TEXT, break_long_words=True)

    for line in lines_to_print:
        send_to_printer(PRINT_PADDING_LEFT + line)
        send_to_printer("\n")
    send_to_printer("\n")

def send_to_printer(text):
    p = subprocess.Popen(["lpr", "-o", "raw", "-P", PRINTER_NAME], stdin=subprocess.PIPE)
    p.communicate(input=text.encode("cp850", errors="ignore"))


if __name__ == '__main__':
    run_chatbot()
