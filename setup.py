from setuptools import setup, find_packages

setup(
    name="cli-gentle-scout",
    version="0.2.7",
    packages=find_packages(),
    install_requires=[
        "pandas>=2.1.0",
        "numpy>=1.26.0",
        "matplotlib>=3.8.0",
    ],
)
