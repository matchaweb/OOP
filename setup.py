"""Packaging configuration for StatEase.

Build:   python setup.py sdist bdist_wheel
Upload:  twine upload --repository testpypi dist/*   (test first)
         twine upload dist/*                         (real PyPI)
"""

import re
from pathlib import Path

from setuptools import find_packages, setup

here = Path(__file__).parent

# Read the version from statease/__init__.py so it is defined in one place.
version = re.search(r'__version__\s*=\s*"([^"]+)"',
                    (here / "statease" / "__init__.py").read_text()).group(1)

setup(
    # The name on PyPI, used for:  pip install statease-2a
    # (The plain name "statease" is already taken on PyPI.)
    name="statease-2a",
    version=version,
    description="A small object-oriented statistics library for Python.",
    long_description=(here / "README.md").read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    author="Group 1 - BSDS-2A (Badilla, Cala-or, Ganzon, Oclarit, Tapia)",
    author_email="calaor.gillianmarrielle123@gmail.com",   # TODO: replace with a real email
    url="https://github.com/matchaweb/OOP",
    project_urls={"Source": "https://github.com/matchaweb/OOP"},
    license="MIT",
    keywords="statistics python oop data-science library descriptive-statistics",
    # The folder that gets installed. This is what decides the IMPORT name:
    #     import statease
    # find_packages() finds the "statease/" folder (tests are left out).
    packages=find_packages(exclude=["tests", "tests.*"]),
    python_requires=">=3.8",
    install_requires=[],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Intended Audience :: Education",
        "Topic :: Scientific/Engineering :: Mathematics",
    ],
)
