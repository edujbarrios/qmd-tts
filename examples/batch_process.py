# Batch Processing Example

from pathlib import Path
from qmd_tts import QmdTTSReader

def batch_process_qmd_files(input_dir, output_dir, presets=None):
    """
    Process all .qmd files in a directory with multiple voice presets
    for AI training dataset generation
    
    Args:
        input_dir: Directory containing .qmd files
        output_dir: Directory for output audio files
        presets: List of preset names, or None for default
    """
    input_path = Path(input_dir)
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Default presets for diverse training data
    if presets is None:
        presets = ['us_normal', 'uk_normal', 'es_spain']
    
    # Find all .qmd files
    qmd_files = list(input_path.glob('*.qmd'))
    print(f"Found {len(qmd_files)} .qmd files")
    
    total_processed = 0
    for qmd_file in qmd_files:
        print(f"\n{'='*60}")
        print(f"Processing: {qmd_file.name}")
        print(f"{'='*60}")
        
        for preset in presets:
            try:
                # Create reader with preset
                reader = QmdTTSReader(preset=preset)
                
                # Generate output filename
                output_file = output_path / f"{qmd_file.stem}_{preset}.mp3"
                
                # Process file
                reader.process_qmd_file(str(qmd_file), str(output_file))
                total_processed += 1
                
                print(f"✓ Created: {output_file.name}")
            except Exception as e:
                print(f"✗ Error with {preset}: {e}")
    
    print(f"\n{'='*60}")
    print(f"Batch processing complete!")
    print(f"Total audio files created: {total_processed}")
    print(f"Output directory: {output_path}")
    print(f"{'='*60}")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python batch_process.py <input_directory> [output_directory]")
        print("\nExample:")
        print("  python batch_process.py ./documents ./audio_dataset")
        sys.exit(1)
    
    input_dir = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else './output'
    
    # Define voice presets for diverse training data
    voice_presets = [
        'us_normal',
        'us_slow',
        'uk_normal',
        'es_spain',
        'es_mexico'
    ]
    
    batch_process_qmd_files(input_dir, output_dir, voice_presets)
