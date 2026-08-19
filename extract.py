import os
import numpy as np
from PIL import Image
import pydicom

def is_dicom_file(file_path):
    """Safely checks if a file is a valid DICOM file by reading its header."""
    try:
        pydicom.dcmread(file_path, stop_before_pixels=True)
        return True
    except Exception:
        return False

def extract_all_dicom_in_dir():
    # Look at the current working directory where the script is executed
    current_dir = os.getcwd()
    print(f"Scanning directory: {current_dir}\n")
    
    # List all entries in the folder
    files = [f for f in os.listdir(current_dir) if os.path.isfile(os.path.join(current_dir, f))]
    
    dicom_count = 0
    
    for filename in files:
        file_path = os.path.join(current_dir, filename)
        
        # Skip hidden OS files (like .DS_Store on Mac) or the script itself
        if filename.startswith('.') or filename.endswith('.py'):
            continue
            
        # Check if the file is a valid DICOM structure
        if not is_dicom_file(file_path):
            continue
            
        dicom_count += 1
        # Extract the file name without its extension to use as the folder name
        original_file_name = os.path.splitext(filename)[0]
        output_folder = os.path.join(".", "extracted_frames", original_file_name)
        
        print(f"Processing [{filename}] -> Saving to: {output_folder}")
        
        try:
            # Read full pixel dataset
            ds = pydicom.dcmread(file_path)
            
            if 'PixelData' not in ds:
                print(f"  --> Skipped: No pixel data found in {filename}.")
                continue
                
            # Create the unique output folder for this specific file
            if not os.path.exists(output_folder):
                os.makedirs(output_folder)
                
            pixel_array = ds.pixel_array
            
            # Handle Multi-frame (3D Matrix)
            if len(pixel_array.shape) == 3:
                num_frames = pixel_array.shape[0]
                print(f"  --> Multi-frame DSA sequence detected ({num_frames} frames).")
                
                for i in range(num_frames):
                    frame = pixel_array[i]
                    # Normalize pixel intensities dynamically to 0-255 range
                    frame_min, frame_max = np.min(frame), np.max(frame)
                    if frame_max > frame_min:
                        frame_normalized = ((frame - frame_min) / (frame_max - frame_min) * 255).astype(np.uint8)
                    else:
                        frame_normalized = np.zeros(frame.shape, dtype=np.uint8)
                        
                    img = Image.fromarray(frame_normalized)
                    img.save(os.path.join(output_folder, f"frame_{i:03d}.png"))
            
            # Handle Single-frame (2D Matrix)
            else:
                print("  --> Single frame image detected.")
                frame_min, frame_max = np.min(pixel_array), np.max(pixel_array)
                if frame_max > frame_min:
                    frame_normalized = ((pixel_array - frame_min) / (frame_max - frame_min) * 255).astype(np.uint8)
                else:
                    frame_normalized = np.zeros(pixel_array.shape, dtype=np.uint8)
                    
                img = Image.fromarray(frame_normalized)
                img.save(os.path.join(output_folder, "single_frame.png"))
                
        except Exception as e:
            print(f"  --> Error processing {filename}: {e}")
            
    if dicom_count == 0:
        print("No valid DICOM files found in this directory.")
    else:
        print(f"\nFinished! Processed {dicom_count} medical image file(s).")

if __name__ == "__main__":
    extract_all_dicom_in_dir()

