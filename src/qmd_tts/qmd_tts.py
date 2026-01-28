#!/usr/bin/env python3
"""
Text-to-Speech tool for Quarto Markdown (.qmd) files
Supports Spanish and English using Google Text-to-Speech (gTTS)
"""

import argparse
import os
import re
import sys
from pathlib import Path
from typing import Optional, Dict, Any

try:
    from gtts import gTTS
except ImportError:
    print("Error: gTTS library not found. Please install it with: pip install gTTS")
    sys.exit(1)

try:
    from . import config as CONFIG
except ImportError:
    try:
        import config as CONFIG
    except ImportError:
        print("Warning: config.py not found. Using default settings.")
        CONFIG = None


class QmdTTSReader:
    """Text-to-Speech reader for Quarto Markdown files"""
    
    def __init__(self, language: str = None, preset: str = None, 
                 voice_config: Dict[str, Any] = None):
        """
        Initialize the TTS reader
        
        Args:
            language: Language code ('en' for English, 'es' for Spanish)
            preset: Voice preset name from CONFIG.VOICE_PRESETS
            voice_config: Custom voice configuration dict
        """
        # Determine language and voice settings
        if preset and CONFIG and hasattr(CONFIG, 'VOICE_PRESETS'):
            if preset in CONFIG.VOICE_PRESETS:
                self.voice_config = CONFIG.VOICE_PRESETS[preset].copy()
                self.language = self.voice_config['lang']
                print(f"Using preset: {preset} - {self.voice_config.get('description', '')}")
            else:
                print(f"Warning: Preset '{preset}' not found. Using default settings.")
                preset = None
        
        if not preset:
            # Use language or default from CONFIG
            if language is None:
                self.language = CONFIG.DEFAULT_LANGUAGE if CONFIG else 'en'
            else:
                self.language = language
            
            # Get voice settings from CONFIG
            if CONFIG and hasattr(CONFIG, 'VOICE_SETTINGS'):
                self.voice_config = CONFIG.VOICE_SETTINGS.get(self.language, {}).copy()
                self.voice_config['lang'] = self.language
            else:
                # Default settings if CONFIG not available
                self.voice_config = {
                    'lang': self.language,
                    'tld': 'com',
                    'slow': False
                }
        
        # Override with custom config if provided
        if voice_config:
            self.voice_config.update(voice_config)
        
        # Display configuration
        lang_name = 'Spanish' if self.language == 'es' else 'English'
        speed = 'slow' if self.voice_config.get('slow', False) else 'normal'
        tld = self.voice_config.get('tld', 'com')
        print(f"Initialized TTS reader:")
        print(f"  Language: {lang_name}")
        print(f"  Accent: {tld}")
        print(f"  Speed: {speed}")
    
    def extract_text_from_qmd(self, qmd_path: str) -> str:
        """
        Extract readable text from a .qmd file
        
        Args:
            qmd_path: Path to the .qmd file
            
        Returns:
            Extracted text content
        """
        if not os.path.exists(qmd_path):
            raise FileNotFoundError(f"File not found: {qmd_path}")
        
        with open(qmd_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove YAML frontmatter (between --- markers at the start)
        content = re.sub(r'^---\s*\n.*?\n---\s*\n', '', content, flags=re.DOTALL)
        
        # Remove code blocks (```...```)
        content = re.sub(r'```[\s\S]*?```', '', content)
        
        # Remove inline code (`...`)
        content = re.sub(r'`[^`]+`', '', content)
        
        # Remove HTML comments
        content = re.sub(r'<!--[\s\S]*?-->', '', content)
        
        # Remove markdown links but keep the text [text](url) -> text
        content = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', content)
        
        # Remove images ![alt](url)
        content = re.sub(r'!\[([^\]]*)\]\([^\)]+\)', '', content)
        
        # Remove markdown headers # but keep the text
        content = re.sub(r'^#+\s*', '', content, flags=re.MULTILINE)
        
        # Remove bold and italic markers
        content = re.sub(r'[*_]{1,3}([^*_]+)[*_]{1,3}', r'\1', content)
        
        # Remove extra whitespace and empty lines
        content = re.sub(r'\n\s*\n', '\n\n', content)
        content = content.strip()
        
        return content
    
    def text_to_speech(self, text: str, output_path: str):
        """
        Convert text to speech and save as audio file
        
        Args:
            text: Text to convert to speech
            output_path: Path where to save the audio file
        """
        if not text.strip():
            print("Warning: No text to convert to speech")
            return
        
        print(f"\nGenerating speech for {len(text)} characters...")
        
        try:
            # Create gTTS object with configured settings
            tts = gTTS(
                text=text,
                lang=self.voice_config.get('lang', self.language),
                tld=self.voice_config.get('tld', 'com'),
                slow=self.voice_config.get('slow', False)
            )
            
            # Save to file
            tts.save(output_path)
            print(f"\nAudio saved to: {output_path}")
        except Exception as e:
            print(f"Error generating speech: {e}")
            print("\nNote: gTTS requires an internet connection to work.")
            sys.exit(1)
    
    def process_qmd_file(self, qmd_path: str, output_path: Optional[str] = None):
        """
        Process a .qmd file and generate speech
        
        Args:
            qmd_path: Path to the .qmd file
            output_path: Path for output audio file (optional)
        """
        print(f"\nProcessing: {qmd_path}")
        
        # Extract text from qmd file
        text = self.extract_text_from_qmd(qmd_path)
        
        if not text.strip():
            print("Error: No text content found in the file")
            return
        
        # Show preview based on CONFIG
        show_preview = CONFIG.SHOW_TEXT_PREVIEW if CONFIG and hasattr(CONFIG, 'SHOW_TEXT_PREVIEW') else True
        preview_length = CONFIG.PREVIEW_LENGTH if CONFIG and hasattr(CONFIG, 'PREVIEW_LENGTH') else 200
        
        if show_preview:
            print(f"\nExtracted text preview (first {preview_length} chars):")
            print("-" * 50)
            print(text[:preview_length] + "..." if len(text) > preview_length else text)
            print("-" * 50)
        
        # Generate output path if not provided
        if output_path is None:
            qmd_file = Path(qmd_path)
            
            # Get output settings from CONFIG
            if CONFIG:
                output_dir = getattr(CONFIG, 'OUTPUT_DIRECTORY', None)
                output_prefix = getattr(CONFIG, 'OUTPUT_PREFIX', '')
                output_suffix = getattr(CONFIG, 'OUTPUT_SUFFIX', '')
                output_format = getattr(CONFIG, 'OUTPUT_FORMAT', 'mp3')
            else:
                output_dir = None
                output_prefix = ''
                output_suffix = ''
                output_format = 'mp3'
            
            # Build output filename
            filename = output_prefix + qmd_file.stem + output_suffix + '.' + output_format
            
            # Build output path
            if output_dir:
                output_dir_path = Path(output_dir)
                output_dir_path.mkdir(parents=True, exist_ok=True)
                output_path = str(output_dir_path / filename)
            else:
                output_path = str(qmd_file.parent / filename)
        
        # Check if file exists and handle overwrite
        if os.path.exists(output_path):
            overwrite = CONFIG.OVERWRITE_EXISTING if CONFIG and hasattr(CONFIG, 'OVERWRITE_EXISTING') else True
            if not overwrite:
                print(f"\nWarning: Output file already exists: {output_path}")
                response = input("Overwrite? (y/n): ")
                if response.lower() != 'y':
                    print("Operation cancelled.")
                    return
        
        # Convert to speech
        self.text_to_speech(text, output_path)


def main():
    """Main function to run the TTS tool"""
    parser = argparse.ArgumentParser(
        description="Convert Quarto Markdown (.qmd) files to speech - Generate audio for AI training datasets",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # English (default)
  qmd-tts document.qmd
  
  # Spanish
  qmd-tts document.qmd -l es
  
  # Custom output file
  qmd-tts document.qmd -o output.mp3
  
  # Use a voice preset
  qmd-tts document.qmd --preset us_slow
  
  # UK accent
  qmd-tts document.qmd --preset uk_normal
        """
    )
    
    parser.add_argument(
        'input_file',
        help='Path to the .qmd file to convert'
    )
    
    parser.add_argument(
        '-l', '--language',
        choices=['en', 'es'],
        default=None,
        help='Language for TTS (en=English, es=Spanish). Default: from CONFIG or en'
    )
    
    parser.add_argument(
        '-o', '--output',
        help='Output audio file path (default: same name as input with .mp3 extension)'
    )
    
    parser.add_argument(
        '--preset',
        help='Voice preset name (us_normal, us_slow, uk_normal, es_spain, etc.)'
    )
    
    args = parser.parse_args()
    
    # Create TTS reader with preset or language
    reader = QmdTTSReader(language=args.language, preset=args.preset)
    
    # Process the file
    reader.process_qmd_file(args.input_file, args.output)


if __name__ == "__main__":
    main()
