from setuptools import find_packages, setup


setup(
    name="evolveres",
    version="0.1.0",
    description="A lightweight academic research radar for incremental literature tracking and frontier monitoring.",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    python_requires=">=3.9",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "evolveres=evolveres.cli:main",
        ],
    },
    license="MIT",
)
