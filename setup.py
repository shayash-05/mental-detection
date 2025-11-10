"""
Setup script for Mental Health AI System
"""

from setuptools import setup, find_packages

setup(
    name="mental-health-ai",
    version="1.0.0",
    description="AI-Driven Early Detection and Intervention System for Mental Health Disorders",
    author="Your Name",
    packages=find_packages(),
    install_requires=[
        "numpy>=1.21.0",
        "pandas>=1.3.0",
        "scikit-learn>=1.0.0",
        "tensorflow>=2.10.0",
        "librosa>=0.9.0",
        "opencv-python>=4.6.0",
        "Pillow>=9.0.0",
        "Flask>=2.2.0",
        "matplotlib>=3.5.0",
        "seaborn>=0.12.0",
    ],
    python_requires=">=3.8",
)

