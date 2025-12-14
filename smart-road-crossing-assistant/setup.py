from setuptools import setup, find_packages

setup(
    name="smart-road-crossing-assistant",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A smart assistant for safe road crossing using traffic signal detection.",
    long_description=open('README.md').read(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/smart-road-crossing-assistant",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "opencv-python",
        "numpy",
        "pyttsx3"
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
)