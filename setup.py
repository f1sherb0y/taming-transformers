from setuptools import find_packages, setup

setup(
    name="taming-transformers",
    version="0.0.1",
    description="Taming Transformers for High-Resolution Image Synthesis",
    packages=find_packages(),
    install_requires=[
        "torch==2.8.0",
        "numpy==2.2.6",
        "scipy==1.16.1",
        "opencv-python==4.12.0.88",
        "tqdm",
        "einops==0.8.1",
        "omegaconf==2.3.0",
        "pytorch-lightning==2.5.4",
        "transformers==4.56.0",
        "albumentations==2.0.8",
        "torchvision==0.23.0",
        "streamlit==1.49.1",
    ],
)
