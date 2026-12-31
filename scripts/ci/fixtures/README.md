# Windows CLI 场景输入

这些文件来自本仓库[已通过的 Windows 业务矩阵](https://github.com/partme-ai/full-aigc-plugins/actions/runs/40062178411)，保留原始字节。复现业务回归请使用 Git 检出，市场源码归档不含本目录。

| 文件 | 来源及许可 | 原始锁文件 |
| --- | --- | --- |
| camera.nef | [raw.pixls.us](https://raw.pixls.us/) 样本 5227，Nikon D2H，[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) | [样本记录](../light_raw_fixture.lock.json) |
| text-detection.rten、text-recognition.rten | Robert Knight，[Ocrs](https://github.com/robertknight/ocrs-models) 文字检测及识别模型，[模型卡](https://huggingface.co/robertknight/ocrs)，[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | [模型记录](../pdf_ocr_models.lock.json) |

原始下载地址和 SHA-256 保留在对应锁文件中。更新输入时核对来源、许可和实际字节，使用匹配的 CLI 重新跑完整场景。不要用同名文件或其他格式的权重替换。
