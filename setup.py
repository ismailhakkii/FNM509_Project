"""
FNM-509 Setup Script
Installation and dependency check
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="fnm509",
    version="3.0.0",
    author="TÜBİTAK 2204-A Project Team",
    author_email="fnm509project@email.com",
    description="FNM-509: Fibonacci-Based Post-Quantum Lattice Cryptosystem",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/[username]/FNM509_Project",
    project_urls={
        "Bug Tracker": "https://github.com/[username]/FNM509_Project/issues",
        "Documentation": "https://github.com/[username]/FNM509_Project/docs",
        "Source Code": "https://github.com/[username]/FNM509_Project",
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
        "Intended Audience :: Science/Research",
        "Topic :: Security :: Cryptography",
        "Topic :: Scientific/Engineering :: Mathematics",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "cryptography>=41.0.0",  # AES-256-GCM support
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.4.0",
        ],
        "docs": [
            "sphinx>=7.0.0",
            "sphinx-rtd-theme>=1.3.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "fnm509=main:main",
            "fnm509-gui=main:main",
            "fnm509-test=test_final:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.md", "*.txt"],
    },
    keywords=[
        "post-quantum cryptography",
        "NTRU",
        "lattice-based encryption",
        "Fibonacci sequence",
        "IMO 2023",
        "hybrid encryption",
        "AES-GCM",
        "combinatorial compression",
    ],
    zip_safe=False,
)
