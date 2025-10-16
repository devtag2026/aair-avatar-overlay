FROM nvidia/cuda:12.1.1-runtime-ubuntu22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y python3 python3-pip ffmpeg libsndfile1 git && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY scripts/vendor_wav2lip.sh /app/scripts/vendor_wav2lip.sh
RUN bash /app/scripts/vendor_wav2lip.sh || true
COPY requirements.gpu.txt ./requirements.gpu.txt
RUN pip3 install --no-cache-dir -r requirements.gpu.txt
COPY . /app
CMD ["python3","main.py"]
