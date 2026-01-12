import tkinter as tk
from tkinter import messagebox, filedialog
from PyPDF2 import PdfMerger

# Main Window
root = tk.Tk()
root.title("Merge PDF files")
root.geometry("500x500")

# Listbox
listbox = tk.Listbox(root, width=100)
listbox.pack(pady=10, expand=True)

def select_pdfs():
    files = filedialog.askopenfilenames(
        title= "Select PDF files",
        filetypes=[("PDF files", "*.pdf")],
    )
    for file in files:
        listbox.insert(tk.END, file)


def merge_pdfs():
    if listbox.size() == 0:
        messagebox.showwarning("Warning", "No PDF files selected")
        return

    save_path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF files", "*.pdf")],
    )

    if not save_path:
        return

    merger = PdfMerger()
    for i in range(listbox.size()):
        merger.append(listbox.get(i))

    merger.write(save_path)
    merger.close()

    messagebox.showinfo("Success", "PDFs merged successfully")


# Buttons
tk.Button(root, text="Add PDFs", command=select_pdfs).pack(pady=10)
tk.Button(root, text="Merge PDFs", command=merge_pdfs).pack(pady=10)

# Start GUI
root.mainloop()