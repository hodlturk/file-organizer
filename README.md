# Smart File Organizer 📂

A Python automation script that declutters your folders (like Downloads) by automatically organizing files into subdirectories based on their file extensions.

## Features
- **Automatic Sorting:** Categorizes files into Images, Documents, Videos, Music, Archives, etc.
- **Customizable:** Easily add new file types or categories in the configuration dictionary.
- **Safe:** Creates folders if they don't exist and handles unknown file types.

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/yourusername/file-organizer.git
    ```
2.  No external dependencies required! (Uses standard library).

## Usage

1.  Open `main.py`.
2.  Set the `TARGET_DIR` variable to the folder you want to organize (e.g., `C:/Users/You/Downloads`).
3.  Run the script:
    ```bash
    python main.py
    ```
4.  Watch your files get instantly sorted!

## Categories
- **Images:** .jpg, .png, .gif...
- **Documents:** .pdf, .docx, .txt...
- **Videos:** .mp4, .mkv...
- **Music:** .mp3, .wav...
- **Archives:** .zip, .rar...
