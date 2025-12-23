## 📘 PDF to Audiobook Converter 🎧
## 🔹 Project Overview

- This project converts a PDF file into an audio file (audiobook).
- The user selects a PDF.
- The app reads the text from the PDF.
- The text is cleaned.
- The cleaned text is converted into speech (MP3 audio).

- This project is built using Python and a simple desktop GUI.

## 🔹 Why This Project?

Many people:

- Cannot read PDFs easily

- Prefer listening instead of reading

- Have vision problems

This project helps by turning PDF text into audio.

## 🔹 What This Project Does (Simple Steps)

1. User opens the app

2. User selects a PDF file

3. App reads text from the PDF

4. App cleans the text

5. App converts text to speech

6. Audio file is saved as MP3

That’s it.
No complex setup for the user.

## 🔹 Technologies Used 🛠
Tool	Purpose
Python	Main programming language
Tkinter	GUI (buttons, window)
pypdf	Read text from PDF
pyttsx3	Offline text-to-speech
gTTS	Online text-to-speech (MP3)

## 🔹 Project Folder Structure 📂
pdf_to_audiobook/
│
├── app.py               # Main GUI application
├── pdf_reader.py        # Reads text from PDF
├── text_cleaner.py      # Cleans extracted text
├── tts_engine.py        # Converts text to audio
├── utils.py             # Helper functions
├── requirements.txt    # Required libraries
├── output_audio/        # Generated audio files
└── README.md            # Project documentation

## 🔹 Explanation of Each File (Very Simple)
## ▶ app.py

- Main file of the project

- Creates the window

- Handles button clicks

- Connects all other files together

## ▶ pdf_reader.py

- Opens the selected PDF

- Reads text page by page

- Uses pypdf

- Returns full text

## ▶ text_cleaner.py

- Removes extra spaces

- Fixes broken lines

- Removes unwanted symbols

- Makes text ready for speech

## ▶ tts_engine.py

- Converts text into audio

- Uses:

    - pyttsx3 for offline WAV

    - gTTS for online MP3

- Saves audio in output_audio folder

## ▶ utils.py

- Small helper functions

- Validates PDF file

- Splits large text into parts

- Prevents errors during conversion

## 🔹 How Text-to-Speech Works Here 🔊

1. Cleaned text is passed to TTS engine

2. Text is converted into speech

3. MP3 file is generated

4. File is saved automatically

## 🔹 Output Example 🎵

After conversion:

output_audio/
└── sample.pdf → sample.mp3


The user can play this audio like an audiobook.

## 🔹 Features ✅

✔ Simple GUI
✔ Easy PDF selection
✔ Clean audio output
✔ Offline + Online TTS
✔ Beginner-friendly code
✔ Modular design

## 🔹 Limitations ⚠

- Works only with text-based PDFs

- Internet needed for MP3 (gTTS)

- Large PDFs may take time

## 🔹 Future Improvements 🚀

- Add language selection

- Add pause/resume audio

- Support scanned PDFs (OCR)

- Add progress bar

- Convert chapter-wise audio

## 🔹 How to Run the Project ▶



1. Install requirements

pip install -r requirements.txt


2. Run the application

python app.py

## 🔹 Conclusion 🏁

This project shows:

- File handling

- PDF processing

- Text cleaning

- Text-to-speech conversion

- GUI development in Python

It is useful, working, and easy to understand.