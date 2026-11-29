# 纱由美 JP-Extra 三种声线

这里收录了纱由美表人格、纱由美里人格和夏乃由语三套日语语音模型，也提供本机试听工作台。三套模型各自加载，适用于 Style-Bert-VITS2 2.7.0 JP-Extra。

| 声线 | 使用场景 | 模型目录 |
| --- | --- | --- |
| 纱由美表人格 | 校园、公开交流 | [sayumi_public_jpextra](model_assets/sayumi_public_jpextra/) |
| 纱由美里人格 | 私下对话 | [sayumi_private_jpextra](model_assets/sayumi_private_jpextra/) |
| 夏乃由语 | 直播互动、开播和收播 | [sayumi_streamer_jpextra](model_assets/sayumi_streamer_jpextra/) |

## 下载和启动

1. 下载并完整解压工作台 ZIP。包内有三套模型、Editor、启动脚本和日语词典。 [下载工作台](https://github.com/RobinwithLove/sayumi/releases/download/jpextra-final-20261130/Sayumi_JPExtra_Workbench_20261130.zip)
2. Windows 使用 WSL2 Ubuntu，双击 `start_editor.cmd`。Ubuntu 下可在解压目录运行 `bash workbench/start.sh`。首次启动需要 Python 3.10、`venv` 和网络，用于安装推理依赖、日语 BERT 和 OpenJTalk 基础词典。已有旧工作台的机器可复用本机依赖和日语缓存。
3. 在浏览器打开工作台，选择对应声线。试听可从日语 `JP`、风格 `Neutral`、语速 `1.0` 开始。 [打开本机工作台](http://127.0.0.1:17800/)

## 试听文本

试听文档收录了三种声线的 18 条台词，以及专名读音、停顿和拖音的写法。夏乃第 18 句收播时，保留 `今夜はここまで。おつどるちぇ～～♪` 里的句号和两个全角波浪号。 [试听文本与注意事项](试听文本与注意事项.md)

## 导入已有的 Style-Bert-VITS2 环境

用 Git 获取时，先在仓库目录执行 `git lfs pull`。把需要的模型目录复制到 Style-Bert-VITS2 的 `model_assets` 下，同目录的 `.safetensors`、`config.json` 和 `style_vectors.npy` 一起使用。在仓库或解压包根目录可执行 `sha256sum -c model_assets/SHA256SUMS.txt` 校验文件。

## 上游组件

- 推理与编辑器。 [Style-Bert-VITS2 2.7.0](https://github.com/litagin02/Style-Bert-VITS2/tree/2.7.0) · [Style-Bert-VITS2-Editor v0.4.3](https://github.com/litagin02/Style-Bert-VITS2-Editor/tree/v0.4.3)
- 基础模型与日语文本组件。 [JP-Extra 底模](https://huggingface.co/litagin/Style-Bert-VITS2-2.0-base-JP-Extra) · [京都大学 DeBERTa](https://huggingface.co/ku-nlp/deberta-v2-large-japanese-char-wwm/tree/547b0e8b044fba3f9b84d0ab9f990440bd130c8b)