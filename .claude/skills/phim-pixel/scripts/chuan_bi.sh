#!/usr/bin/env bash
# Cài thư viện, tải mô hình giọng và sửa bộ nhớ đệm Hugging Face. Chạy một lần mỗi máy mới.
set -euo pipefail
pip install -q "vieneu==3.8.5" "tokenizers<1" faster-whisper numpy scipy pillow matplotlib fonttools opencv-python-headless
# onnxruntime mới từ chối mô hình nằm sau liên kết tệp, nên đổi liên kết thành tệp thật
mkdir -p "${HF_HOME:-$HOME/.cache/huggingface}/hub"            # máy mới chưa có thư mục này thì find báo lỗi và cả script dừng
sua() { find "${HF_HOME:-$HOME/.cache/huggingface}/hub" -path '*/snapshots/*' -type l 2>/dev/null | while read -r l; do r=$(readlink -f "$l"); rm "$l"; ln "$r" "$l" 2>/dev/null || cp "$r" "$l"; done; }
sua
python3 -c 'from vieneu import Vieneu; Vieneu(mode="v3turbo", device="cpu", backend="onnx", threads=2)' >/dev/null 2>&1 || true
sua
python3 -c 'from vieneu import Vieneu; Vieneu(mode="v3turbo", device="cpu", backend="onnx", threads=2); print("giọng sẵn sàng")' 2>/dev/null
