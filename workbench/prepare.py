"""Prepare the pinned Style-Bert-VITS2 Editor and Japanese BERT."""

import hashlib
import shutil
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from huggingface_hub import hf_hub_download


ENGINE = "Style-Bert-VITS2-2.7.0"
BERT = "deberta-v2-large-japanese-char-wwm"
BERT_REVISION = "547b0e8b044fba3f9b84d0ab9f990440bd130c8b"
BERT_FILES = (
    "config.json",
    "model.safetensors",
    "special_tokens_map.json",
    "tokenizer.json",
    "tokenizer_config.json",
    "vocab.txt",
)
VENDOR_HASHES = {
    "sbv2-2.7.0.zip": "08cda991213c178769d411fe7ad5a0613cbb705590271a62718e10d83674a264",
    "editor-out.zip": "e24d890f8f90d8efc01918e604c8a5b45e016ef7d1ef29cc8039d32eb42508b2",
}


def prepare_editor(workbench: Path, runtime: Path) -> None:
    with TemporaryDirectory(prefix="editor-", dir=runtime) as directory:
        staging = Path(directory)
        for asset, sha256 in VENDOR_HASHES.items():
            archive = workbench / "vendor" / asset
            if hashlib.sha256(archive.read_bytes()).hexdigest() != sha256:
                raise ValueError(f"Invalid bundled archive: {archive}")
            with ZipFile(archive) as contents:
                contents.extractall(staging)
        engine = staging / ENGINE
        shutil.copytree(staging / "out", engine / "static", dirs_exist_ok=True)
        shutil.copyfile(
            workbench / "dictionary" / "default.csv", engine / "dict_data" / "default.csv"
        )
        engine.rename(runtime / ENGINE)


def prepare_bert(engine: Path, previous_engine: Path) -> None:
    target = engine / "bert" / BERT
    previous = previous_engine / "bert" / BERT
    target.mkdir(parents=True, exist_ok=True)
    for filename in BERT_FILES:
        local_file = target / filename
        if local_file.is_file():
            continue
        if local_file.is_symlink():
            local_file.unlink()
        if (previous / filename).is_file():
            local_file.symlink_to(previous / filename)
            continue
        print(f"Preparing Japanese BERT: {filename}", flush=True)
        hf_hub_download(
            repo_id=f"ku-nlp/{BERT}",
            revision=BERT_REVISION,
            filename=filename,
            local_dir=target,
        )


if __name__ == "__main__":
    workbench = Path(__file__).resolve().parent
    runtime, previous_engine = map(Path, sys.argv[1:])
    engine = runtime / ENGINE
    if not (engine / "server_editor.py").is_file():
        prepare_editor(workbench, runtime)
    prepare_bert(engine, previous_engine)
