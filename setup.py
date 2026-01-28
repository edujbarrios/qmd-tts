"""
Setup configuration for QMD-TTS package
Install with: pip install .
Or in development mode: pip install -e .
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the README file
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding='utf-8')

setup(
    name="qmd-tts",
    version="1.0.0",
    author="Eduardo J. Barrios",
    author_email="eduardojbarriosgarcia@gmail.com",
    description="Text-to-Speech generator for Quarto Markdown files - AI training dataset creation tool",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/edujbarrios/qmd-tts",
    project_urls={
        "Bug Tracker": "https://github.com/edujbarrios/qmd-tts/issues",
        "Documentation": "https://github.com/edujbarrios/qmd-tts#readme",
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Multimedia :: Sound/Audio :: Speech",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.8",
    install_requires=[
        "gTTS>=2.3.0",
        "pydub>=0.25.1",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "qmd-tts=qmd_tts.qmd_tts:main",
        ],
    },
    include_package_data=True,
    keywords="text-to-speech, tts, quarto, markdown, qmd, ai-training, dataset-generation, speech-synthesis",
    zip_safe=False,
)
