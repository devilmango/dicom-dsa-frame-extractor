# DICOM DSA Frame Extractor

A lightweight Python utility designed to scan a directory for DICOM medical image files (such as Digital Subtraction Angiography / DSA reports compatible with Siemens Syngo FastView) and automatically extract their image frames into organized subfolders.

## Features

- **Batch Processing**: Scans the current working directory and automatically processes all files.
- **Robust File Validation**: Safely reads file headers to identify valid DICOM payloads, even if clinical files are missing the `.dcm` file extension.
- **Multi-Frame Support**: Automatically handles both single-frame images and multi-frame video/cine loops (standard for DSA runs).
- **Dynamic Normalization**: Automatically scales high-bit medical pixel data (12-bit or 16-bit grayscale matrices) down to viewable 8-bit bounds (`0-255`) to prevent crushed blacks or blown-out highlights.
- **Clean Structure**: Organizes outputs dynamically under `./extracted_frames/<original_file_name>/`.

## Directory Structure Strategy

When executed, the script creates structured folders based on the original filenames:

```text
📁 current_directory/
│── 📄 extract.py
│── 📄 dsa_run_01.dcm
│── 📄 dsa_run_02            <-- (Works perfectly without extensions)
└── 📁 extracted_frames/
    ├── 📁 dsa_run_01/
    │   ├── 🖼️ frame_000.png
    │   └── 🖼️ frame_001.png
    └── 📁 dsa_run_02/
        ├── 🖼️ frame_000.png
        └── 🖼️ frame_001.png
```

## Prerequisites

Ensure you have Python 3.7+ installed on your system.

## Installation & Environment Setup

It is highly recommended to use a Python virtual environment to isolate dependencies and prevent package conflicts.

### 1. Create a Virtual Environment
Navigate to your project directory in your terminal and run:

**On macOS / Linux:**
```bash
python3 -m venv .venv
```

**On Windows:**
```cmd
python -m venv .venv
```

### 2. Activate the Virtual Environment

**On macOS / Linux:**
```bash
source .venv/bin/activate
```

**On Windows (Command Prompt):**
```cmd
.venv\Scripts\activate.bat
```

**On Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

*(You will know it's working when you see `(.venv)` appear at the beginning of your terminal prompt line).*

### 3. Install Dependencies via requirements.txt
With your virtual environment activated, install all required core libraries and medical image decompression plugins at once:

```bash
pip install -r requirements.txt
```

## Usage

1. Place the `extract.py` script directly into the directory containing your clinical raw data or exported Syngo FastView file streams.
2. Open your Terminal or Command Prompt and ensure your `.venv` is activated.
3. Run the script:

```bash
python extract.py
```

## Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to modify or expand.

## License
[MIT](https://choosealicense.com/licenses/mit)

