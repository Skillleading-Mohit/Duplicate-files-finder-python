# Duplicate File Finder

A lightweight Python app to find duplicate files in a given directory. It can run with a graphical user interface (GUI) or fall back to command-line interface (CLI) if GUI is not available.

## Features

- Recursively scans directories for duplicate files
- Identifies duplicates based on identical **filename**, **file size**, and **file extension**
- Fast scanning (no file content reading required)
- GUI mode using Tkinter for easy directory selection and result viewing
- Automatic fallback to CLI mode if GUI is unavailable
- Handles inaccessible files gracefully
- Uses only Python standard library modules

## Requirements

- Python 3.x
- For GUI mode: Tcl/Tk must be properly installed (usually included with Python installations)

## Duplicate Detection Criteria

Files are considered duplicates if they have:
- The same filename (case-sensitive)
- The same file size in bytes
- The same file extension

This approach is fast and identifies files that are likely copies, though it doesn't verify content similarity.

## Usage

### GUI Mode (Preferred)

1. Run the script:
   ```
   python duplicate_finder.py
   ```

2. If GUI is available, a window opens:
   - Click "Select Directory" to browse and choose a folder
   - The app scans and displays results in the scrollable text area
   - Results show duplicate groups with file paths

### CLI Mode (Fallback)

If GUI is not available, the app automatically switches to command-line:

1. Run with a directory path:
   ```
   python duplicate_finder.py /path/to/directory
   ```

2. Replace `/path/to/directory` with the actual path to scan

3. Results are printed to the console

## Example Output

### GUI Mode
Results displayed in the text area:
```
Scanning for duplicate files in: C:\Users\User\Documents

Found 2 group(s) of duplicate files:

Duplicate group (Name: photo.jpg, Size: 1024000 bytes, Ext: .jpg):
  C:\Users\User\Documents\photo.jpg
  C:\Users\User\Documents\backup\photo.jpg

Duplicate group (Name: report.pdf, Size: 204800 bytes, Ext: .pdf):
  C:\Users\User\Documents\report.pdf
  C:\Users\User\Documents\archive\report.pdf
```

### CLI Mode
Console output:
```
Scanning for duplicate files in: /home/user/documents

Found 2 group(s) of duplicate files:

Duplicate group (Name: photo.jpg, Size: 1024000 bytes, Ext: .jpg):
  /home/user/documents/photo.jpg
  /home/user/documents/backup/photo.jpg

Duplicate group (Name: report.pdf, Size: 204800 bytes, Ext: .pdf):
  /home/user/documents/report.pdf
  /home/user/documents/archive/report.pdf
```

## Notes

- The app first attempts GUI mode; if it fails (e.g., Tcl/Tk not installed), it uses CLI
- Scanning is fast since it only checks file metadata, not contents
- Empty files are not considered duplicates unless they match all criteria
- Symbolic links are followed to their targets
- The scan may take time for directories with many files