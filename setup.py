#!/usr/bin/env python
"""Setup.py for MES Messenger Package"""
from setuptools import setup, find_packages
import os

# Read README
readme_path = os.path.join(os.path.dirname(__file__), "README.md")
with open(readme_path, "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="mes-duchoang",
    version="1.0.0",
    author="Du Choang",
    author_email="duchoang@example.com",
    description="MES Messenger - A pygame-based messenger application with server and client",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/mes-duchoang",
    packages=find_packages(),
    py_modules=["main", "mes_client"],  # Include root-level Python scripts
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Environment :: X11 Applications",
        "Topic :: Communications :: Chat",
    ],
    python_requires=">=3.7",
    install_requires=[
        "pygame>=2.0.0",
    ],
    entry_points={
        "console_scripts": [
            "mes-server=main:main",
            "mes-client=mes_client:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
    keywords="messenger chat pygame server client",
)
