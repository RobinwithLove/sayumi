#!/usr/bin/env bash
set -euo pipefail

workbench="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
project="$(dirname -- "$workbench")"
runtime="${SAYUMI_WORKBENCH_HOME:-${XDG_DATA_HOME:-$HOME/.local/share}/sayumi-jpextra-final-20261130}"
previous="$HOME/.local/share/sayumi-jpextra-editor-2.7.0"
previous_engine="$previous/engine/Style-Bert-VITS2-2.7.0"

while read -r hash file; do
  if [[ "$file" == *.safetensors ]]; then
    weight="$project/$file"
    if [[ ! -f "$weight" ]] || [[ "$(stat -c %s -- "$weight")" -lt 100000000 ]]; then
      printf 'Missing model weight: %s\nRun git lfs pull or use the full release ZIP.\n' "$file" >&2
      exit 1
    fi
  fi
done < "$project/model_assets/SHA256SUMS.txt"

mkdir -p -- "$runtime"
python="$runtime/venv/bin/python"
if [[ ! -f "$runtime/venv/.ready" ]]; then
  if [[ -x "$previous/.venv/bin/python" ]]; then
    python="$previous/.venv/bin/python"
  else
    python3.10 -m venv "$runtime/venv"
    "$python" -m pip install --disable-pip-version-check \
      --index-url https://download.pytorch.org/whl/cpu 'torch==2.3.1+cpu'
    "$python" -m pip install --disable-pip-version-check -r "$workbench/requirements.txt"
    touch "$runtime/venv/.ready"
  fi
fi

"$python" "$workbench/prepare.py" "$runtime" "$previous_engine"
engine="$runtime/Style-Bert-VITS2-2.7.0"
jtalk="$previous_engine/cache/openjtalk/open_jtalk_dic_utf_8-1.11"
if [[ -f "$jtalk/sys.dic" && -z "${OPEN_JTALK_DICT_DIR:-}" ]]; then
  export OPEN_JTALK_DICT_DIR="$jtalk"
fi
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
export OMP_NUM_THREADS="${OMP_NUM_THREADS:-4}" MKL_NUM_THREADS="${MKL_NUM_THREADS:-4}"
cd -- "$engine"
exec "$python" -u server_editor.py --device cpu --skip_static_files --model_dir "$project/model_assets" --port 17800 "$@"
