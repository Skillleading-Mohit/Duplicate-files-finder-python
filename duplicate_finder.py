import os
import sys
try:
    import tkinter as tk
    from tkinter import filedialog, scrolledtext
    TKINTER_AVAILABLE = True
except ImportError:
    TKINTER_AVAILABLE = False

def find_duplicates(root_path):
    """Find duplicate files by name, size, and extension."""
    file_groups = {}
    for dirpath, dirnames, filenames in os.walk(root_path):
        for filename in filenames:
            filepath = os.path.join(dirpath, filename)
            if os.path.isfile(filepath):
                try:
                    size = os.path.getsize(filepath)
                    name = filename
                    ext = os.path.splitext(filename)[1]
                    key = (name, size, ext)
                    if key in file_groups:
                        file_groups[key].append(filepath)
                    else:
                        file_groups[key] = [filepath]
                except OSError:
                    continue  # Skip files we can't access
    # Filter to only duplicates
    duplicates = {k: v for k, v in file_groups.items() if len(v) > 1}
    return duplicates

def browse_directory():
    path = filedialog.askdirectory()
    if path:
        text_area.delete(1.0, tk.END)
        text_area.insert(tk.END, f"Scanning for duplicate files in: {path}\n")
        root.update()  # Update GUI to show scanning message
        duplicates = find_duplicates(path)
        if not duplicates:
            text_area.insert(tk.END, "No duplicate files found.\n")
        else:
            text_area.insert(tk.END, f"\nFound {len(duplicates)} group(s) of duplicate files:\n")
            for key, files in duplicates.items():
                name, size, ext = key
                text_area.insert(tk.END, f"\nDuplicate group (Name: {name}, Size: {size} bytes, Ext: {ext}):\n")
                for file in files:
                    text_area.insert(tk.END, f"  {file}\n")

if __name__ == "__main__":
    if TKINTER_AVAILABLE:
        try:
            root = tk.Tk()
            root.title("Duplicate File Finder")
            root.geometry("600x400")

            browse_button = tk.Button(root, text="Select Directory", command=browse_directory)
            browse_button.pack(pady=10)

            text_area = scrolledtext.ScrolledText(root, wrap=tk.WORD)
            text_area.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

            root.mainloop()
        except Exception as e:
            print(f"GUI not available ({e}). Falling back to command-line interface.")
            TKINTER_AVAILABLE = False
    
    if not TKINTER_AVAILABLE:
        # Command-line interface
        if len(sys.argv) != 2:
            print("Usage: python duplicate_finder.py <path>")
            sys.exit(1)
        
        path = sys.argv[1]
        if not os.path.exists(path):
            print(f"Error: Path '{path}' does not exist.")
            sys.exit(1)
        
        if not os.path.isdir(path):
            print(f"Error: '{path}' is not a directory.")
            sys.exit(1)
        
        print(f"Scanning for duplicate files in: {path}")
        duplicates = find_duplicates(path)
        
        if not duplicates:
            print("No duplicate files found.")
        else:
            print(f"\nFound {len(duplicates)} group(s) of duplicate files:")
            for key, files in duplicates.items():
                name, size, ext = key
                print(f"\nDuplicate group (Name: {name}, Size: {size} bytes, Ext: {ext}):")
                for file in files:
                    print(f"  {file}")