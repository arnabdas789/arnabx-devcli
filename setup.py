from setuptools import setup, find_packages
setup(
    name="arnabx-devcli",
    version="1.0.0",
    description="Zero-dependency terminal developer toolkit by ArnabX",
    author="Arnab Das",
    packages=find_packages(),
    entry_points={"console_scripts": ["arnabx=arnabx_cli.main:run"]},
    python_requires=">=3.8",
)
