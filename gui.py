"""Application bureau (Tkinter) : conversion de documents en Markdown.

Réutilise la logique de ``converters.py`` (mêmes formats : .pdf, .pptx, .docx,
extraction d'images, OCR des PDF scannés). La conversion tourne dans un thread
afin de ne pas figer l'interface (l'OCR peut prendre quelques secondes).
"""

import os
import queue
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from converters import CONVERTERS, convert, output_ext

ALLOWED = sorted(CONVERTERS.keys())
FILETYPES = [
    ("Fichiers supportés", " ".join(f"*{e}" for e in ALLOWED)),
    ("Word (.docx)", "*.docx"),
    ("PowerPoint (.pptx)", "*.pptx"),
    ("PDF (.pdf)", "*.pdf"),
    ("Images (.jpg .jpeg .png)", "*.jpg *.jpeg *.png"),
    ("Tous les fichiers", "*.*"),
]


class ConverterApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Document → Markdown")
        self.geometry("820x620")
        self.minsize(640, 480)

        self.source_path = None
        self.markdown = ""
        self.images = []  # liste de (nom, octets)
        self.result_queue = queue.Queue()

        self._build_ui()

    # ------------------------------------------------------------------ UI
    def _build_ui(self):
        # Barre supérieure : sélection de fichier + conversion.
        top = ttk.Frame(self, padding=10)
        top.pack(fill="x")

        self.pick_btn = ttk.Button(top, text="📂 Choisir un fichier…", command=self.pick_file)
        self.pick_btn.pack(side="left")

        self.path_var = tk.StringVar(value="Aucun fichier sélectionné")
        ttk.Label(top, textvariable=self.path_var, foreground="#666").pack(
            side="left", padx=10, fill="x", expand=True
        )

        self.convert_btn = ttk.Button(
            top, text="Convertir", command=self.start_convert, state="disabled"
        )
        self.convert_btn.pack(side="right")

        # Barre d'actions sur le résultat.
        actions = ttk.Frame(self, padding=(10, 0))
        actions.pack(fill="x")

        self.save_btn = ttk.Button(
            actions, text="💾 Enregistrer", command=self.save_result, state="disabled"
        )
        self.save_btn.pack(side="left")

        self.copy_btn = ttk.Button(
            actions, text="Copier", command=self.copy_result, state="disabled"
        )
        self.copy_btn.pack(side="left", padx=6)

        self.info_var = tk.StringVar(value="")
        ttk.Label(actions, textvariable=self.info_var, foreground="#4f8cff").pack(side="right")

        # Aperçu du Markdown.
        body = ttk.Frame(self, padding=10)
        body.pack(fill="both", expand=True)

        self.text = tk.Text(body, wrap="word", font=("Consolas", 10), undo=False)
        scroll = ttk.Scrollbar(body, command=self.text.yview)
        self.text.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        self.text.pack(side="left", fill="both", expand=True)
        self.text.insert("1.0", "Le Markdown converti s'affichera ici.")
        self.text.configure(state="disabled")

        # Barre de statut.
        self.status = ttk.Label(self, text="Prêt", relief="sunken", anchor="w", padding=4)
        self.status.pack(fill="x", side="bottom")

    # -------------------------------------------------------------- actions
    def pick_file(self):
        path = filedialog.askopenfilename(title="Choisir un document", filetypes=FILETYPES)
        if not path:
            return

        ext = os.path.splitext(path)[1].lower()
        if ext not in CONVERTERS:
            messagebox.showerror(
                "Format non supporté",
                f"Extension « {ext} » non gérée.\nFormats acceptés : {', '.join(ALLOWED)}",
            )
            return

        self.source_path = path
        self.path_var.set(os.path.basename(path))
        self.convert_btn.configure(state="normal")
        self.status.configure(text=f"Fichier prêt : {os.path.basename(path)}")

    def start_convert(self):
        if not self.source_path:
            return
        # Désactive les boutons pendant le traitement.
        self.convert_btn.configure(state="disabled")
        self.pick_btn.configure(state="disabled")
        self.save_btn.configure(state="disabled")
        self.copy_btn.configure(state="disabled")
        self.info_var.set("")
        self.status.configure(text="Conversion en cours… (l'OCR peut prendre quelques secondes)")

        path = self.source_path
        threading.Thread(target=self._convert_worker, args=(path,), daemon=True).start()
        self.after(100, self._poll_result)

    def _convert_worker(self, path):
        """Exécuté dans un thread : ne touche pas directement à l'UI."""
        try:
            markdown, images = convert(path)
            self.result_queue.put(("ok", markdown, images))
        except Exception as exc:  # noqa: BLE001
            self.result_queue.put(("error", str(exc), None))

    def _poll_result(self):
        """Vérifie périodiquement si le thread a fini (boucle Tk)."""
        try:
            status, payload, images = self.result_queue.get_nowait()
        except queue.Empty:
            self.after(100, self._poll_result)
            return

        self.pick_btn.configure(state="normal")
        self.convert_btn.configure(state="normal")

        if status == "error":
            self.status.configure(text="Échec de la conversion")
            messagebox.showerror("Erreur lors de la conversion", payload)
            return

        self.markdown = payload
        self.images = images or []
        self._show_markdown(self.markdown)
        self.save_btn.configure(state="normal")
        self.copy_btn.configure(state="normal")

        img_info = f" — {len(self.images)} image(s)" if self.images else ""
        self.info_var.set(f"Converti{img_info}")
        self.status.configure(
            text=f"Conversion terminée : {len(self.markdown)} caractères{img_info}"
        )

    def _show_markdown(self, md):
        self.text.configure(state="normal")
        self.text.delete("1.0", "end")
        self.text.insert("1.0", md)
        self.text.configure(state="disabled")

    def copy_result(self):
        if not self.markdown:
            return
        self.clipboard_clear()
        self.clipboard_append(self.markdown)
        self.status.configure(text="Markdown copié dans le presse-papiers")

    def save_result(self):
        if not self.markdown:
            return

        ext = output_ext(self.source_path)
        default = os.path.splitext(os.path.basename(self.source_path))[0] + ext
        if ext == ".txt":
            title = "Enregistrer le texte"
            filetypes = [("Texte", "*.txt"), ("Tous les fichiers", "*.*")]
        else:
            title = "Enregistrer le Markdown"
            filetypes = [("Markdown", "*.md"), ("Tous les fichiers", "*.*")]
        out_path = filedialog.asksaveasfilename(
            title=title,
            defaultextension=ext,
            initialfile=default,
            filetypes=filetypes,
        )
        if not out_path:
            return

        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(self.markdown)

        # Écrit les images dans un dossier images/ à côté du .md.
        saved_imgs = 0
        if self.images:
            img_dir = os.path.join(os.path.dirname(out_path), "images")
            os.makedirs(img_dir, exist_ok=True)
            for name, blob in self.images:
                with open(os.path.join(img_dir, name), "wb") as fh:
                    fh.write(blob)
            saved_imgs = len(self.images)

        msg = f"Enregistré :\n{out_path}"
        if saved_imgs:
            msg += f"\n+ {saved_imgs} image(s) dans le dossier « images/ »"
        self.status.configure(text=f"Enregistré : {os.path.basename(out_path)}")
        messagebox.showinfo("Enregistré", msg)


if __name__ == "__main__":
    ConverterApp().mainloop()
