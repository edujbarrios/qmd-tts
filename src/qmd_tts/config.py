"""
Configuration file for Text-to-Speech (TTS) converter
Optimized for generating audio datasets for AI model training
"""

# =============================================================================
# LANGUAGE CONFIGURATION
# =============================================================================

# Default language
# Options: 'en' (English), 'es' (Spanish)
DEFAULT_LANGUAGE = 'en'

# =============================================================================
# VOICE CONFIGURATION BY LANGUAGE
# =============================================================================

VOICE_SETTINGS = {
    'en': {
        # Top-level domain for regional accent
        # Options: 'com' (US), 'co.uk' (UK), 'com.au' (Australia), 'ca' (Canada), 'co.in' (India)
        'tld': 'com',  # US accent by default
        
        # Speech speed
        # True = slow, False = normal
        'slow': False,
        
        # Voice description
        'description': 'English (US) - Normal speed'
    },
    
    'es': {
        # Top-level domain for regional Spanish accent
        # Options: 'com' (Neutral), 'es' (Spain), 'com.mx' (Mexico), 'com.ar' (Argentina)
        'tld': 'com',  # Neutral Spanish by default
        
        # Speech speed
        'slow': False,
        
        # Voice description
        'description': 'Spanish (Neutral) - Normal speed'
    }
}

# =============================================================================
# AUDIO CONFIGURATION
# =============================================================================

# Audio output format
# gTTS always generates MP3, but you can change the file extension
OUTPUT_FORMAT = 'mp3'  # Options: 'mp3'

# Default output directory
# None = same directory as input file
# Example: 'output' = 'output' folder in current directory
OUTPUT_DIRECTORY = None

# Prefix for output files
# Useful for organizing generated files
OUTPUT_PREFIX = ''  # Example: 'tts_' would result in 'tts_document.mp3'

# Suffix for output files
OUTPUT_SUFFIX = ''  # Example: '_audio' would result in 'document_audio.mp3'

# =============================================================================
# PROCESSING CONFIGURATION
# =============================================================================

# Show extracted text preview
SHOW_TEXT_PREVIEW = True

# Maximum preview length in characters
PREVIEW_LENGTH = 300

# Continue if output file already exists
OVERWRITE_EXISTING = True

# =============================================================================
# ADVANCED VOICE VARIATIONS
# =============================================================================

# You can add more voice variations here for AI training dataset diversity

VOICE_PRESETS = {
    'us_normal': {
        'lang': 'en',
        'tld': 'com',
        'slow': False,
        'description': 'English US - Normal'
    },
    'us_slow': {
        'lang': 'en',
        'tld': 'com',
        'slow': True,
        'description': 'English US - Slow (for learning)'
    },
    'uk_normal': {
        'lang': 'en',
        'tld': 'co.uk',
        'slow': False,
        'description': 'English UK - Normal'
    },
    'australia_normal': {
        'lang': 'en',
        'tld': 'com.au',
        'slow': False,
        'description': 'English Australia - Normal'
    },
    'es_spain': {
        'lang': 'es',
        'tld': 'es',
        'slow': False,
        'description': 'Español España - Normal'
    },
    'es_mexico': {
        'lang': 'es',
        'tld': 'com.mx',
        'slow': False,
        'description': 'Español México - Normal'
    },
    'es_argentina': {
        'lang': 'es',
        'tld': 'com.ar',
        'slow': False,
        'description': 'Spanish Argentina - Normal'
    },
    'es_slow': {
        'lang': 'es',
        'tld': 'com',
        'slow': True,
        'description': 'Spanish - Slow (for learning/training)'
    }
}

# =============================================================================
# USAGE NOTES
# =============================================================================

"""
HOW TO USE THIS FILE:

1. CHANGE DEFAULT LANGUAGE:
   Edit DEFAULT_LANGUAGE = 'es' or 'en'

2. CHANGE ACCENT/SPEED:
   Edit the options in VOICE_SETTINGS for each language

3. USE A VOICE PRESET:
   Run: python -m qmd_tts document.qmd --preset us_slow
   (requires modification of main script)

4. CHANGE AUDIO OUTPUT:
   Edit OUTPUT_DIRECTORY, OUTPUT_PREFIX, or OUTPUT_SUFFIX

ACCENT EXAMPLES:

English:
  - 'com': United States
  - 'co.uk': United Kingdom
  - 'com.au': Australia
  - 'ca': Canada
  - 'co.in': India

Spanish:
  - 'com': Neutral
  - 'es': Spain
  - 'com.mx': Mexico
  - 'com.ar': Argentina

SPEED:
  - slow=False: Normal speed (recommended for general reading)
  - slow=True: Slow speed (useful for language learning or clearer pronunciation in AI training)

AI TRAINING TIPS:
  - Use different accents (tld) to create diverse training data
  - Mix slow and normal speeds for better model generalization
  - Generate multiple audio versions with different voice presets
"""
