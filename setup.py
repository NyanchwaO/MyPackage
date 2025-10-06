from setuptools import setup, find_packages

setup(
    name="MyPackage",
    version="0.1",
    packages=find_packages(exclude=("tests*",)),
    license="MIT",
    description="EDSA example python package",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    install_requires=["numpy"],
    url="https://github.com/Nyanchwao/MyPackage",
    author="Tonny Nyanchwa",
    author_email="winttonny@gmail.com",
)