# 纱由美 JP-Extra 三种声线最终版

本版使用 Style-Bert-VITS2 2.7.0 JP-Extra。表人格、里人格和夏乃由语各自使用独立模型。加载权重时使用同目录下的 `config.json` 和 `style_vectors.npy`。

| 声线 | 最终选择 | ASR | 说话人 | 综合分 | 选用依据 |
| --- | --- | ---: | ---: | ---: | --- |
| 纱由美表人格 | [e22 / s3784](model_assets/sayumi_public_jpextra/) | 0.942643 | 0.701479 | 0.870294 | 本组 Val 综合分第 1 |
| 纱由美里人格 | [A 组 e4 / s828](model_assets/sayumi_private_jpextra/) | 0.972056 | 0.769680 | 0.911343 | 人工试听选定，较原 e17 的说话人分提高 0.025857 |
| 夏乃由语 | [e25 / s1125](model_assets/sayumi_streamer_jpextra/) | 0.940909 | 0.713516 | 0.872691 | 本组 Val 综合分第 1 |

三组分开评分，表人格 20 条，里人格 22 条，夏乃 12 条。里人格 A 组 e4 是从原 e17 热启动后第 4 轮的导出。它和 2026-11-26 第二轮训练的同名 e4 是两份权重。

## 下载和启动

1. 下载[工作台 ZIP](https://github.com/RobinwithLove/sayumi/releases/download/jpextra-final-20261130/Sayumi_JPExtra_Workbench_20261130.zip)并完整解压。包内含三份最终权重、Editor、启动脚本和词典。
2. Windows 在已安装 Ubuntu 的 WSL2 上双击 `start_editor.cmd`。Ubuntu 也可从解压目录运行 `bash workbench/start.sh`。首次运行需要 Python 3.10、`venv` 和联网获取推理依赖、日语 BERT 及 OpenJTalk 基础词典。有旧工作台的本机可复用其依赖和日语缓存。
3. 浏览器打开 [本机工作台](http://127.0.0.1:17800/)，选对应模型。试听用日语 `JP`、风格 `Neutral`、语速 `1.0`。完整台词和需要保留的标点见 [试听文本与注意事项](试听文本与注意事项.md)。

通过 Git 下载时，在仓库目录执行 `git lfs pull` 取得三份实际权重。已有 Style-Bert-VITS2 2.7.0 的同事可以直接复制三个模型目录到自己的 `model_assets`。在解压包根目录运行 `sha256sum -c model_assets/SHA256SUMS.txt` 可校验九个模型文件。

## 收播句输入

夏乃第 18 句的最后一段使用 `今夜はここまで。おつどるちぇ～～♪`。两个全角波浪号用于拖长 `ちぇ`，句号给收播口号留出停顿。完整台词可直接从试听文档复制。

## 上游组件

工作台封装了 [Style-Bert-VITS2 2.7.0](https://github.com/litagin02/Style-Bert-VITS2/tree/2.7.0) 和 [Style-Bert-VITS2-Editor v0.4.3](https://github.com/litagin02/Style-Bert-VITS2-Editor/tree/v0.4.3)。模型从 [JP-Extra 底模](https://huggingface.co/litagin/Style-Bert-VITS2-2.0-base-JP-Extra) 微调。日语前端使用 [京都大学 DeBERTa 模型](https://huggingface.co/ku-nlp/deberta-v2-large-japanese-char-wwm/tree/547b0e8b044fba3f9b84d0ab9f990440bd130c8b)。
