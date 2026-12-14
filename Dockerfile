FROM astral/uv:python3.13-trixie-slim

# System dependency needed by lightgbm
RUN apt-get -y update && \
    apt-get install -y libgomp1

# Install project dependencies (development ones excluded, also for uv run)
ENV UV_NO_DEV=1
COPY pyproject.toml .
RUN uv sync

<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec
COPY app ./app
COPY train.py .
COPY src ./src
CMD ["bash", "-c", "./app/run.sh"]
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
=======
<<<<<<< HEAD
COPY train.py .
COPY src ./src
CMD ["uv", "run", "train.py"]
=======
COPY main.py .
COPY src ./src
CMD ["uv", "run", "main.py"]
>>>>>>> bb21623c0ff7a2635d8474a0680b1468a7cc7904
>>>>>>> 85c0b00f439f19549768e04ee0916ab4c8894013
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec
