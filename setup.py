from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="uniswap-poolspy-mcp",
    version="0.1.0",
    author="Uniswap PoolSpy Team",
    author_email="info@example.com",
    description="An MCP server that tracks newly created liquidity pools on Uniswap across nine blockchain networks",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/iflow-mcp/uniswap-poolspy-mcp",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.13",
    install_requires=[
        "httpx>=0.28.1",
        "mcp[cli]>=1.4.1",
        "python-dotenv>=1.0.1",
    ],
    entry_points={
        "console_scripts": [
            "uniswap-poolspy-mcp=main:main",
        ],
    },
)