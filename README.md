# 论文 AI 检测报告复核 Skill

解释报告分数，逐段核对草稿、数字和出处，列出仍需作者确认的事项。它不会计算 AI 率、鉴定作者身份或承诺降低分数。

[下载安装包](https://github.com/QXLY-Scholar-AI/paper-ai-report-review/releases/download/v1.0.0/paper-ai-report-review.zip) · [查看规则](paper-ai-report-review/SKILL.md) · [问卷练习](paper-ai-report-review/example/case.md)

## 用 Codex 试一次

1. 下载上面的 ZIP 并解压。找到直接包含 SKILL.md 的 paper-ai-report-review 文件夹。
2. 把这个文件夹放进你的项目的 `.agents/skills/` 下，重新打开项目。也可以直接打开解压后的文件夹，让助手先读 SKILL.md 再做练习。
3. 发送下面这段。

```
请用 $paper-ai-report-review 完成技能目录里 example/case.md 的练习。
先读案例和 records.csv，复算保留的问卷数，再与 answer.md 对照。
告诉我 40% 能说明什么、哪几条记录被算了两遍、哪些问题还得问作者。
```

练习使用虚构材料。示例中 4 份问卷同时命中两项排除条件，保留 100 份。实际建模人数要另查。

## 换成自己的材料

```
请用 $paper-ai-report-review 核对我指定的报告截图、送检稿和写作记录。
先按图例解释数字，再把标记段落与草稿、文献或数据对上。
每处列出文件名、位置和仍缺的证据。不要改动原件，也不要推断我是否使用过 AI。
```

只提供允许共享且已去除个人信息的材料。先确认所用助手的数据处理方式和学校、期刊的要求。技能只含规则、虚构练习与本地复算脚本。调用在线助手时，所选内容仍可能交给服务商处理。

## 单独复算两项排除条件

在含 SKILL.md 的目录中执行 `python scripts/check_counts.py example/records.csv`。需 Python 3.9 或更新版，无第三方依赖。仅脚本本身离线运行。

输入为 UTF-8 CSV，列名为 id、missing、duplicate。每行代表一次提交，id 唯一。两个标记同时针对同一批原始记录，1 表示该行需排除，0 表示未命中。若第二项只在第一轮保留记录上统计，请先确认筛选流程，不能直接套用示例。

## 解释报告时可对照

- [Turnitin 对合格文本的定义](https://guides.turnitin.com/hc/en-us/articles/22774058814093-Using-the-AI-Writing-Report)
- [GPTZero 对整篇分类置信度的说明](https://support.gptzero.me/articles/4965048546-how-do-i-interpret-a-gptzero-result)

不同版本的报告以其对应图例为准。