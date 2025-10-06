from tiatoolbox.wsicore.wsireader import WSIReader
from PIL import Image
import argparse
import os

def create_thumbnail(wsi_path, output_folder, resolution=1.0):
    # Open WSI
    wsi = WSIReader.open(wsi_path)

    # Create thumbnail
    thumbnail = wsi.slide_thumbnail(resolution=resolution)
    thumbnail_img = Image.fromarray(thumbnail)

    # Ensure output folder exists
    os.makedirs(output_folder, exist_ok=True)

    # Prepare output file path
    base_name = os.path.basename(wsi_path).replace(".svs", "_thumbnail.png")
    output_path = os.path.join(output_folder, base_name)

    # Save thumbnail
    thumbnail_img.save(output_path)
    print(f"Thumbnail saved as {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Create thumbnail from a WSI file")
    parser.add_argument("--input", type=str, required=True, help="Path to the input SVS file")
    parser.add_argument("--output", type=str, required=True, help="Folder to save the thumbnail")
    parser.add_argument("--resolution", type=float, default=1.0, help="Resolution of the thumbnail (default 1.0)")

    args = parser.parse_args()

    create_thumbnail(args.input, args.output, args.resolution)