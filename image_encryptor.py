import os
import numpy as np
import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

# ==================== Appearance ==================== #
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# ==================== Main Window ==================== #
app = ctk.CTk()
app.title("Image Encryption Tool - Task 02")
app.geometry("1100x700")

# Enable resizability & maximize support
app.resizable(True, True)
app.minsize(900, 600)

# Configure layout grid so main content fills available space
app.grid_rowconfigure(1, weight=1)
app.grid_columnconfigure(0, weight=1)

# ==================== Variables ==================== #
selected_path = None
original_image = None
processed_image = None
is_encrypted = False

# ==================== Fast Helper Functions ==================== #
def show_image(img, label):
    """Generates a larger preview (up to 600x600) that fills the grey card while maintaining aspect ratio."""
    preview = img.copy()
    preview.thumbnail((600, 600), Image.Resampling.LANCZOS)
    photo = ImageTk.PhotoImage(preview)
    label.configure(image=photo, text="")
    label.image = photo  # Keep reference to prevent garbage collection

def select_image():
    """Opens file dialog to select an image."""
    global selected_path, original_image, processed_image, is_encrypted
    
    file_types = [("Image files", "*.png *.jpg *.jpeg *.bmp *.tiff")]
    file_path = filedialog.askopenfilename(title="Select Image", filetypes=file_types)
    
    if file_path:
        try:
            selected_path = file_path
            original_image = Image.open(selected_path)
            processed_image = None
            is_encrypted = False
            
            show_image(original_image, original_label)
            result_label.configure(image="", text="Result preview will appear here")
            result_label.image = None
            
            status_label.configure(text=f"Loaded: {os.path.basename(selected_path)}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open image:\n{str(e)}")

def xor_process():
    """Fast pixel shuffling / unshuffling based on key seed."""
    global original_image, processed_image, is_encrypted
    
    if original_image is None:
        messagebox.showwarning("Warning", "Please select an image first!")
        return

    key_str = key_entry.get().strip()
    if not key_str.isdigit():
        messagebox.showerror("Invalid Input", "Please enter a valid integer key!")
        return

    key = int(key_str)

    try:
        img_array = np.array(original_image, dtype=np.uint8)
        h, w = img_array.shape[:2]

        # Seed random generator with secret key
        np.random.seed(key)
        
        row_perm = np.random.permutation(h)
        col_perm = np.random.permutation(w)

        if not is_encrypted:
            # ENCRYPTION: Scramble rows and columns
            scrambled = img_array[row_perm, :, :][:, col_perm, :]
            is_encrypted = True
            status_text = "Image encrypted successfully!"
        else:
            # DECRYPTION: Un-scramble using inverse permutations
            inv_row_perm = np.argsort(row_perm)
            inv_col_perm = np.argsort(col_perm)
            scrambled = img_array[inv_row_perm, :, :][:, inv_col_perm, :]
            is_encrypted = False
            status_text = "Image decrypted successfully!"

        processed_image = Image.fromarray(scrambled)
        show_image(processed_image, result_label)
        status_label.configure(text=status_text)

    except Exception as e:
        messagebox.showerror("Error", f"Processing failed:\n{str(e)}")

def save_image():
    """Saves the processed result image."""
    global processed_image
    
    if processed_image is None:
        messagebox.showwarning("Warning", "No processed image to save!")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png"), ("JPEG Image", "*.jpg"), ("BMP Image", "*.bmp")],
        title="Save Processed Image"
    )
    
    if file_path:
        try:
            processed_image.save(file_path)
            status_label.configure(text=f"Saved to {os.path.basename(file_path)}")
            messagebox.showinfo("Success", f"Image saved successfully to:\n{file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save image:\n{str(e)}")

# ==================== UI Layout ==================== #

# Title Label (Row 0)
title_label = ctk.CTkLabel(
    app, 
    text="Pixel Manipulation Image Encryption / Decryption", 
    font=("Arial", 20, "bold")
)
title_label.grid(row=0, column=0, pady=15, sticky="ew")

# Images Display Frame (Row 1) - Strict 50-50 Equal Split
images_frame = ctk.CTkFrame(app, fg_color="transparent")
images_frame.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")

images_frame.grid_columnconfigure(0, weight=1, uniform="equal_cols")
images_frame.grid_columnconfigure(1, weight=1, uniform="equal_cols")
images_frame.grid_rowconfigure(0, weight=1)

# Left Card: Original Image
original_frame = ctk.CTkFrame(images_frame)
original_frame.grid(row=0, column=0, padx=10, pady=5, sticky="nsew")

orig_head = ctk.CTkLabel(original_frame, text="Original Image", font=("Arial", 16, "bold"))
orig_head.pack(pady=10)

original_label = ctk.CTkLabel(original_frame, text="No Image Selected")
original_label.pack(fill="both", expand=True, padx=15, pady=15)

# Right Card: Processed Image
result_frame = ctk.CTkFrame(images_frame)
result_frame.grid(row=0, column=1, padx=10, pady=5, sticky="nsew")

res_head = ctk.CTkLabel(result_frame, text="Processed Image", font=("Arial", 16, "bold"))
res_head.pack(pady=10)

result_label = ctk.CTkLabel(result_frame, text="Result preview will appear here")
result_label.pack(fill="both", expand=True, padx=15, pady=15)

# Control Frame (Row 2)
control_frame = ctk.CTkFrame(app)
control_frame.grid(row=2, column=0, pady=10)

select_btn = ctk.CTkButton(control_frame, text="Select Image", command=select_image)
select_btn.grid(row=0, column=0, padx=10)

key_entry = ctk.CTkEntry(control_frame, placeholder_text="Secret Key (e.g. 123)")
key_entry.grid(row=0, column=1, padx=10)

encrypt_btn = ctk.CTkButton(control_frame, text="Encrypt / Decrypt", command=xor_process)
encrypt_btn.grid(row=0, column=2, padx=10)

save_btn = ctk.CTkButton(control_frame, text="Save Image", command=save_image)
save_btn.grid(row=0, column=3, padx=10)

# Status Label (Row 3)
status_label = ctk.CTkLabel(app, text="Ready", font=("Arial", 14))
status_label.grid(row=3, column=0, pady=10)

# ==================== Run App ==================== #
if __name__ == "__main__":
    app.mainloop()