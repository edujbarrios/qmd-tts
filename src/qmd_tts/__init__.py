"""
QMD-TTS: Text-to-Speech Generator for Quarto Markdown Files
AI Training Dataset Generation Tool

This package converts Quarto Markdown (.qmd) files into speech audio files,
specifically designed for generating training datasets for AI/ML models.
"""

__version__ = "1.0.0"
__author__ = "Eduardo J. Barrios"
__license__ = "MIT"

from .qmd_tts import QmdTTSReader

__all__ = ['QmdTTSReader']
