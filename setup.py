from setuptools import setup, find_packages

setup(
    name="windows-automation-framework",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "pywinrm>=0.4.3",
        "pywinauto>=0.6.8",
        "click>=8.1.7",
        "pyyaml>=6.0.1",
    ],
    entry_points={
        "console_scripts": [
            "windows-auto=windows_auto.cli:main",
        ],
    },
    author="Your Name",
    author_email="your.email@example.com",
    description="A Windows automation framework using WinRM, PsExec, and pywinauto",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/windows-automation-framework",
    license="MIT",
)