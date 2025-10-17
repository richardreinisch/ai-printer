
# AI-Printer

Talking to my dot matrix printer.

I utilized the Perplexity AI API to access and summarize current information across various domains. 
This capability proves valuable for real-time inquiries, such as instantly retrieving current job listings 
in my local area with formatted output ready for review.

## Architecture

* VOSK Speech-to-Text and Microphone
* Perplexity AI LLM using API (e.g. sonar-pro model) 
* EPSON LX-350 dot matrix printer

## Run

* `python3 main.py`
* say `hey` (only once to wake up STT)
* ask a question (min. 20 chars)
* `response from LLM will be printed`

## Requirements

* `apt install lpr` for printing
* `apt install portaudio19-dev` for pyaudio
* `pip install -r requirements.txt`

## Configuration

* Wake-Up word for STT `hey` is defined in `vosk_wake_up.py`
* STT Model is defined in `vosk_config.json`, find the models at https://alphacephei.com/vosk/models
* `main.py`
  * Printer Name
  * LLM Model and Instructions
* Perplexity API key defined through `PERPLEXITY_API_KEY` environment variable (you can `export PERPLEXITY_API_KEY="[KEY]"` before running in terminal, or add to `.bashrc`, etc.)

## In Action

[![watch video on youtube](https://img.youtube.com/vi/PQBJ-T0WI-w/0.jpg)](https://www.youtube.com/watch?v=PQBJ-T0WI-w)

---

## Legal Information

- This tool uses open-source and paid models. Refer to their respective licenses for compliance.
- Ensure your use case complies with data protection regulations, particularly when handling sensitive or personal information.
- The authors provide no warranty and assume no liability for any issues arising from the use of this tool.

---
