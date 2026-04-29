import os
from huggingface_hub import snapshot_download


"""
设置临时变量

linux:
    export HF_TOKEN="your token"

powershell:
    $env:HF_TOKEN = "your token"

"""
hf_token = os.getenv("HF_TOKEN", "")

endpoint = "https://hf-mirror.com"
proxies = {"https": "http://localhost:7890"}


snapshot_download(
    repo_id="Qwen/Qwen3-VL-2B-Instruct",
    local_dir="models/Qwen3-VL-2B-Instruct",
    repo_type=None, # set None or "model" to download model, set "dataset" to download dataset, set "space" to download space
    # proxies = proxies,
    max_workers=8,
    endpoint = endpoint,
    # token = hf_token
)
