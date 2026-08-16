import tkinter as tk
from tkinter import filedialog, ttk, messagebox
from pathlib import Path
from PIL import Image, ImageTk, UnidentifiedImageError
import threading
import io
from core import remove_bg


class BackgroundRemoverApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        root.title("Background Remover")
        root.geometry("640x700")
        root.resizable(False, False)
        root.configure(bg="#1e1e2a")

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TLabel", background="#1e1e2a", foreground="#e0e0e0")
        style.configure("TButton", background="#6c5ce7", foreground="#fff", borderwidth=0)
        style.map("TButton", background=[("active", "#5a4bd1")])
        style.configure("TCheckbutton", background="#1e1e2a", foreground="#e0e0e0")

        self.input_path: Path | None = None
        self.input_image: Image.Image | None = None
        self.tk_image: ImageTk.PhotoImage | None = None

        header = tk.Label(
            root,
            text="Background Remover",
            font=("Segoe UI", 18, "bold"),
            bg="#1e1e2a",
            fg="#e0e0e0",
        )
        header.pack(pady=(20, 5))

        subtitle = tk.Label(
            root,
            text="Select an image to remove its background",
            font=("Segoe UI", 10),
            bg="#1e1e2a",
            fg="#888",
        )
        subtitle.pack(pady=(0, 20))

        self.canvas = tk.Canvas(
            root,
            width=400,
            height=300,
            bg="#15151e",
            highlightthickness=1,
            highlightbackground="#333",
            relief="flat",
        )
        self.canvas.pack(pady=(0, 10))
        self.canvas.create_text(
            200, 150, text="No image selected", fill="#555", font=("Segoe UI", 12)
        )

        btn_frame = tk.Frame(root, bg="#1e1e2a")
        btn_frame.pack(pady=(0, 10))

        self.select_btn = tk.Button(
            btn_frame,
            text="Select Image",
            command=self.select_image,
            bg="#3d3d4a",
            fg="#e0e0e0",
            font=("Segoe UI", 10),
            padx=16,
            pady=6,
            borderwidth=0,
            cursor="hand2",
        )
        self.select_btn.pack(side="left", padx=5)

        self.save_btn = tk.Button(
            btn_frame,
            text="Save Result",
            command=self.save_result,
            bg="#3d3d4a",
            fg="#e0e0e0",
            font=("Segoe UI", 10),
            padx=16,
            pady=6,
            borderwidth=0,
            cursor="hand2",
            state="disabled",
        )
        self.save_btn.pack(side="left", padx=5)

        self.alpha_var = tk.BooleanVar(value=False)
        alpha_check = tk.Checkbutton(
            root,
            text="Alpha matting (better edges)",
            variable=self.alpha_var,
            bg="#1e1e2a",
            fg="#e0e0e0",
            selectcolor="#1e1e2a",
            font=("Segoe UI", 9),
        )
        alpha_check.pack(pady=(0, 5))

        color_frame = tk.Frame(root, bg="#1e1e2a")
        color_frame.pack(pady=(0, 15))

        color_label = tk.Label(
            color_frame,
            text="BG color (optional):",
            bg="#1e1e2a",
            fg="#aaa",
            font=("Segoe UI", 9),
        )
        color_label.pack(side="left", padx=(0, 8))

        self.bgcolor_btn = tk.Button(
            color_frame,
            text="   ",
            bg="#000000",
            width=2,
            borderwidth=1,
            highlightbackground="#555",
            relief="solid",
            cursor="hand2",
            command=self.pick_color,
        )
        self.bgcolor_btn.pack(side="left")

        self.remove_btn = tk.Button(
            root,
            text="Remove Background",
            command=self.start_remove,
            bg="#6c5ce7",
            fg="#fff",
            font=("Segoe UI", 12, "bold"),
            padx=30,
            pady=10,
            borderwidth=0,
            cursor="hand2",
            state="disabled",
        )
        self.remove_btn.pack(pady=(0, 10))

        self.status_label = tk.Label(
            root,
            text="",
            bg="#1e1e2a",
            fg="#aaa",
            font=("Segoe UI", 9),
        )
        self.status_label.pack()

        self.result_image: Image.Image | None = None
        self.bgcolor = "#000000"

    def pick_color(self):
        from tkinter import colorchooser

        result = colorchooser.askcolor(initialcolor=self.bgcolor, title="Pick background color")
        if result and result[1]:
            self.bgcolor = result[1]
            self.bgcolor_btn.configure(bg=self.bgcolor)

    def select_image(self):
        path = filedialog.askopenfilename(
            title="Select an image",
            filetypes=[
                ("Images", "*.png *.jpg *.jpeg *.webp *.bmp *.tiff"),
                ("All files", "*.*"),
            ],
        )
        if not path:
            return

        try:
            self.input_image = Image.open(path)
            self.input_path = Path(path)
            self.display_image(self.input_image)
            self.remove_btn.configure(state="normal")
            self.save_btn.configure(state="disabled")
            self.result_image = None
            self.status_label.configure(text=f"Loaded: {self.input_path.name}")
        except (FileNotFoundError, UnidentifiedImageError):
            messagebox.showerror("Error", "Could not open the selected image.")

    def display_image(self, img: Image.Image):
        display_img = img.copy()
        display_img.thumbnail((400, 300), Image.LANCZOS)
        self.tk_image = ImageTk.PhotoImage(display_img)
        self.canvas.delete("all")
        self.canvas.config(width=display_img.width, height=display_img.height)
        self.canvas.create_image(
            display_img.width // 2,
            display_img.height // 2,
            image=self.tk_image,
        )

    def start_remove(self):
        if self.input_path is None:
            return
        self.remove_btn.configure(state="disabled", text="Processing...")
        self.status_label.configure(text="Removing background...")
        thread = threading.Thread(target=self.process, daemon=True)
        thread.start()

    def process(self):
        try:
            bgcolor_tuple = None
            if self.bgcolor and self.bgcolor != "#000000":
                h = self.bgcolor.lstrip("#")
                bgcolor_tuple = (
                    int(h[0:2], 16),
                    int(h[2:4], 16),
                    int(h[4:6], 16),
                    255,
                )

            temp_output = Path("_temp_output.png")
            remove_bg(
                str(self.input_path),
                str(temp_output),
                alpha_matting=self.alpha_var.get(),
                bgcolor=bgcolor_tuple,
            )
            self.result_image = Image.open(temp_output).copy()
            temp_output.unlink(missing_ok=True)

            self.root.after(0, self.on_complete)
        except Exception as e:
            err_msg = str(e)
            self.root.after(0, lambda: self.on_error(err_msg))

    def on_complete(self):
        if self.result_image:
            self.display_image(self.result_image)
        self.remove_btn.configure(state="normal", text="Remove Background")
        self.save_btn.configure(state="normal")
        self.status_label.configure(text="Background removed!")

    def on_error(self, msg: str):
        self.remove_btn.configure(state="normal", text="Remove Background")
        self.status_label.configure(text="Error occurred")
        messagebox.showerror("Error", msg)

    def save_result(self):
        if self.result_image is None:
            return
        path = filedialog.asksaveasfilename(
            title="Save result",
            defaultextension=".png",
            filetypes=[("PNG", "*.png"), ("All files", "*.*")],
        )
        if path:
            self.result_image.save(path)
            self.status_label.configure(text=f"Saved to: {Path(path).name}")


def run():
    root = tk.Tk()
    app = BackgroundRemoverApp(root)
    root.mainloop()


if __name__ == "__main__":
    run()
