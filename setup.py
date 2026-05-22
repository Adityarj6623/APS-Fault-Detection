from setuptools import find_packages,setup
from typing import Lists


def get_requirements()->list[str]:
    requirements_list=list[str] =[]
    return requirements_list



setup(
    name="sensor",
    version="0.0.1",
    author='adi',
    author_email="adityarajbg6623@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements(),   #["pymongo"]
)



