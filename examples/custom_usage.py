# Custom Voice Configuration Example

from qmd_tts import QmdTTSReader

# Example 1: Using preset voices
def example_with_presets():
    """Generate multiple versions with different presets"""
    
    presets = ['us_normal', 'uk_normal', 'australia_normal']
    
    for preset in presets:
        reader = QmdTTSReader(preset=preset)
        reader.process_qmd_file(
            'sample_english.qmd',
            f'output_{preset}.mp3'
        )

# Example 2: Custom voice configuration
def example_with_custom_config():
    """Create custom voice settings"""
    
    # Slow British English
    custom_config = {
        'lang': 'en',
        'tld': 'co.uk',
        'slow': True
    }
    
    reader = QmdTTSReader(voice_config=custom_config)
    reader.process_qmd_file(
        'sample_english.qmd',
        'output_custom.mp3'
    )

# Example 3: Generate training dataset with variations
def generate_training_dataset():
    """Create diverse audio for AI training"""
    
    document = 'sample_english.qmd'
    
    configurations = [
        {'preset': 'us_normal', 'output': 'train_us_normal.mp3'},
        {'preset': 'us_slow', 'output': 'train_us_slow.mp3'},
        {'preset': 'uk_normal', 'output': 'train_uk_normal.mp3'},
        {'language': 'es', 'output': 'train_es_neutral.mp3'},
    ]
    
    for config in configurations:
        preset = config.get('preset')
        language = config.get('language')
        output = config['output']
        
        if preset:
            reader = QmdTTSReader(preset=preset)
        else:
            reader = QmdTTSReader(language=language)
        
        reader.process_qmd_file(document, output)
        print(f"Generated: {output}")

if __name__ == "__main__":
    print("Example 1: Using presets")
    example_with_presets()
    
    print("\nExample 2: Custom configuration")
    example_with_custom_config()
    
    print("\nExample 3: Training dataset generation")
    generate_training_dataset()
