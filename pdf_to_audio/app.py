# app.py

import tkinter as tk
from tkinter import filedialog, messagebox
import threading
import os
from datetime import datetime

from pdf_reader import extract_text
from text_cleaner import clean_pdf_text
from tts_engine import TTSEngine
from utils import ensure_directory, split_text_smart, validate_pdf_path


class PDFAudiobookApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF to Audiobook Converter")
        self.root.geometry("600x500")
        self.root.resizable(False, False)

        self.engine = TTSEngine()
        self.selected_pdf = None

        self.setup_ui()

    def setup_ui(self):
        header_frame = tk.Frame(self.root, bg="#2c3e50", height=80)
        header_frame.pack(fill=tk.X)

        lbl_title = tk.Label(
            header_frame,
            text="🎧 PDF to Audiobook",
            font=("Segoe UI", 20, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        lbl_title.pack(pady=20)

        content_frame = tk.Frame(self.root, padx=20, pady=20)
        content_frame.pack(fill=tk.BOTH, expand=True)

        self.lbl_file = tk.Label(
            content_frame, text="No file selected",
            fg="gray", font=("Arial", 10)
        )
        self.lbl_file.pack(pady=(0, 10))

        btn_browse = tk.Button(
            content_frame,
            text="📂 Select PDF File",
            font=("Arial", 11),
            command=self.browse_file,
            width=25,
            bg="#ecf0f1",
            relief="groove"
        )
        btn_browse.pack(pady=5)

        lbl_speed = tk.Label(
            content_frame,
            text="Speaking Speed (Words Per Minute):",
            font=("Arial", 10, "bold")
        )
        lbl_speed.pack(pady=(30, 5))

        self.slider_speed = tk.Scale(
            content_frame,
            from_=100,
            to=300,
            orient=tk.HORIZONTAL,
            length=400,
            tickinterval=50
        )
        self.slider_speed.set(150)
        self.slider_speed.pack(pady=5)

        self.btn_convert = tk.Button(
            content_frame,
            text="▶ Start Conversion",
            font=("Arial", 14, "bold"),
            bg="#27ae60",
            fg="white",
            state=tk.DISABLED,
            command=self.start_thread
        )
        self.btn_convert.pack(pady=40, fill=tk.X)

        self.status_var = tk.StringVar(value="Ready to convert.")
        lbl_status = tk.Label(
            self.root,
            textvariable=self.status_var,
            bd=1,
            relief=tk.SUNKEN,
            anchor=tk.W,
            bg="#bdc3c7",
            padx=10,
            font=("Arial", 9)
        )
        lbl_status.pack(side=tk.BOTTOM, fill=tk.X)

    def browse_file(self):
        file_path = filedialog.askopenfilename(
            title="Select PDF",
            filetypes=[("PDF Files", "*.pdf")]
        )
        if file_path:
            self.selected_pdf = file_path
            self.lbl_file.config(
                text=f"Selected: {os.path.basename(file_path)}",
                fg="#2c3e50"
            )
            self.btn_convert.config(state=tk.NORMAL)
            self.status_var.set("File loaded. Adjust speed and click Start.")

    def start_thread(self):
        self.btn_convert.config(state=tk.DISABLED)
        threading.Thread(target=self.run_conversion, daemon=True).start()

    def run_conversion(self):
        try:
            self.status_var.set("Step 1/4: Reading PDF content...")
            validate_pdf_path(self.selected_pdf)
            ensure_directory("output_audio")

            raw_text = extract_text(self.selected_pdf)
            if not raw_text:
                raise ValueError("Could not extract text from PDF.")

            self.status_var.set("Step 2/4: Cleaning and chunking text...")
            clean_text = clean_pdf_text(raw_text)
            text_chunks = split_text_smart(clean_text)

            self.status_var.set(f"Step 3/4: Converting {len(text_chunks)} chunks...")
            base_name = os.path.splitext(os.path.basename(self.selected_pdf))[0]
            timestamp = datetime.now().strftime("%Y%m%d_%H%M")
            output_path = os.path.join(
                "output_audio", f"{base_name}_{timestamp}.mp3"
            )

            success, msg = self.engine.save_audio(
                text_chunks, output_path,
                speed_rate=self.slider_speed.get()
            )

            if success:
                self.status_var.set("Step 4/4: Done ✅")
                messagebox.showinfo("Success", f"Audiobook saved at:\n{output_path}")
            else:
                messagebox.showerror("Conversion Error", msg)

        except Exception as e:
            messagebox.showerror("Error", str(e))

        finally:
            self.btn_convert.config(state=tk.NORMAL)
            self.status_var.set("Ready.")

            
if __name__ == "__main__":
    root = tk.Tk()
    app = PDFAudiobookApp(root)
    root.mainloop()
