#!/usr/bin/env python3
"""Setup script for DesignPulse-CLI."""
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="designpulse-cli",
    version="1.0.0",
    description="🎨 DesignPulse-CLI - AI Code Aesthetics Enhancement Engine",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="DesignPulse Team",
    license="MIT",
    python_requires=">=3.8",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "designpulse=designpulse.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Topic :: Software Development :: Quality Assurance",
        "Topic :: Utilities",
        "Environment :: Console",
        "Operating System :: OS Independent",
    ],
    keywords=["design", "aesthetics", "frontend", "css", "html", "code-quality", "ai", "cli"],
)
