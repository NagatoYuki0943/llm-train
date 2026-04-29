# 模型下载
from modelscope import snapshot_download

model_dir = snapshot_download(
    "Qwen/Qwen3-VL-2B-Instruct", local_dir="models/Qwen3-VL-2B-Instruct"
)
