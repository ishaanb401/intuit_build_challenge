from setuptools import setup, find_packages

setup(
    name="producer-consumer",
    version="1.0.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.7",
    install_requires=[],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
        ]
    },
    author="Ishaan Bhargava",
    description="Production-ready producer-consumer pattern implementation",
    keywords="threading concurrency producer-consumer pattern queue",
)