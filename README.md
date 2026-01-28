# QMD-TTS: AI Training Audio Dataset Generator

**A specialized tool for converting Quarto Markdown (.qmd) files into speech audio files, designed specifically for generating training datasets for AI and Machine Learning models.**

This is a reduced version of the self-developed tood.

## 🎯 Purpose

This tool is designed for AI researchers and developers who need to generate large-scale audio datasets from text documents for:

- 🤖 **Training speech recognition models**
- 🗣️ **Creating TTS (Text-to-Speech) training datasets**
- 📚 **Building multilingual audio corpora**
- 🧠 **Developing voice AI applications**
- 📊 **Generating labeled audio data for ML pipelines**

## ✨ Key Features

- **Batch Processing**: Convert multiple .qmd files into audio datasets
- **Multilingual Support**: English and Spanish (more languages available via gTTS)
- **Configurable Voice Parameters**: Accent, speed, and voice characteristics
- **Smart Text Extraction**: Automatically cleans markdown formatting for pure text
- **AI-Ready Output**: Generates MP3 files suitable for training pipelines
- **Modular Architecture**: Easy to integrate into existing ML workflows

## 📦 Installation

### Install as a Package (Recommended for AI/ML Use)

```bash
# Clone the repository
git clone https://github.com/edujbarrios/qmd-tts.git
cd qmd-tts

# Install as a package
pip install .

# Or install in development mode (editable)
pip install -e .
```

## 🚀 Quick Start

### As a Command-Line Tool

After installation, use the `qmd-tts` command:

```bash
# Basic usage - English
qmd-tts document.qmd

# Spanish
qmd-tts document.qmd -l es

# Custom output
qmd-tts document.qmd -o output/audio.mp3

# Use a voice preset
qmd-tts document.qmd --preset us_slow
```

### As a Python Module

```python
from qmd_tts import QmdTTSReader

# Initialize reader
reader = QmdTTSReader(language='en')

# Process a file
reader.process_qmd_file('document.qmd', 'output.mp3')

# Use a preset
reader = QmdTTSReader(preset='es_mexico')
reader.process_qmd_file('documento.qmd', 'salida.mp3')
```

### Batch Processing for Dataset Generation

```python
from pathlib import Path
from qmd_tts import QmdTTSReader

# Initialize reader
reader = QmdTTSReader(language='en')

# Process all .qmd files in a directory
input_dir = Path('training_documents')
output_dir = Path('audio_dataset')
output_dir.mkdir(exist_ok=True)

for qmd_file in input_dir.glob('*.qmd'):
    output_file = output_dir / f"{qmd_file.stem}.mp3"
    reader.process_qmd_file(str(qmd_file), str(output_file))
    print(f"Generated: {output_file}")
```

## ⚙️ Configuration

Edit `src/qmd_tts/config.py` to customize:

- **Default language**: `DEFAULT_LANGUAGE = 'en'`
- **Voice settings**: Accent (tld), speed (slow/normal)
- **Output format**: File format and naming conventions
- **Processing options**: Text preview, file overwriting

### Available Voice Presets

```python
# English variants
'us_normal'      # US English - Normal speed
'us_slow'        # US English - Slow (ideal for training)
'uk_normal'      # UK English
'australia_normal' # Australian English

# Spanish variants
'es_spain'       # Spanish (Spain)
'es_mexico'      # Spanish (Mexico)
'es_argentina'   # Spanish (Argentina)
'es_slow'        # Spanish - Slow speed
```

## 🔧 Usage for AI Training

### Creating a Training Dataset

1. **Prepare your text corpus** in .qmd format
2. **Configure voice settings** in `config.py`
3. **Run batch conversion**:

```bash
# Example: Generate 1000 audio files for training
for file in corpus/*.qmd; do
    qmd-tts "$file" -o "dataset/$(basename ${file%.qmd}.mp3)"
done
```

4. **Organize output** for your ML framework (PyTorch, TensorFlow, etc.)

### Integration with ML Pipelines

```python
# Example: Integration with a PyTorch dataset
import torch
from torch.utils.data import Dataset
from qmd_tts import QmdTTSReader
from pydub import AudioSegment

class QMDSpeechDataset(Dataset):
    def __init__(self, qmd_files, transform=None):
        self.qmd_files = qmd_files
        self.reader = QmdTTSReader(language='en')
        self.transform = transform
    
    def __len__(self):
        return len(self.qmd_files)
    
    def __getitem__(self, idx):
        qmd_path = self.qmd_files[idx]
        audio_path = f"temp_{idx}.mp3"
        
        # Generate audio
        self.reader.process_qmd_file(qmd_path, audio_path)
        
        # Load audio
        audio = AudioSegment.from_mp3(audio_path)
        
        # Extract text for labels
        text = self.reader.extract_text_from_qmd(qmd_path)
        
        if self.transform:
            audio = self.transform(audio)
        
        return audio, text
```


## 🌐 Requirements

- Python 3.8 or higher
- Internet connection (gTTS uses Google's online API)
- Dependencies: gTTS, pydub

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

For issues, questions, or contributions, please open an issue on GitHub.

## 🎓 Citation

If you use this tool in your research, please cite:

```bibtex
@software{qmd_tts,
  title={QMD-TTS: AI Training Audio Dataset Generator},
  author={Barrios, Eduardo J.},
  year={2026},
  url={https://github.com/edujbarrios/qmd-tts}
}
```

