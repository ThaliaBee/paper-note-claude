# paper-note-claude

[English](README.md)

一个 [Claude Code](https://claude.ai/code) skill，将 AI 领域论文 PDF 自动转化为结构化深度阅读笔记。

> 笔记默认使用中文书写。

## 生成内容

对一篇 PDF，skill 输出一个包含 8 个板块的 Markdown 文件：

| # | 板块 | 内容 |
|---|------|------|
| 1 | 论文核心信息 | 标题、作者、期刊/会议、数据集、代码仓库、关键词 |
| 2 | 摘要翻译 | Abstract 完整中文翻译 |
| 3 | 创新点 | 论文 contribution 列表逐条翻译 |
| 4 | 研究问题 | 问题描述、现有方法局限、形式化定义 |
| 5 | 方法 | 建模思路简述 + 全部公式及说明 |
| 6 | 实验 | 每个实验的目的、设置、结果、结论 |
| 7 | 局限性与未来方向 | 来自论文 + LLM 思考（清晰标注来源） |
| 8 | 参考文献 | 完整文献列表 |

生成后自动进行幻觉核查，板块一至板块六及板块八的内容会与原文对照校正。

## 安装

```bash
npm install -g paper-note-claude
```

安装时自动配置所需 Python 依赖（`pymupdf`、`pymupdf4llm`）。

**前置要求：** Python 3、Node.js ≥ 14。

## 使用

在 Claude Code 中打开任意文件夹，运行：

```
/paper_note <pdf路径>
/paper_note <pdf路径> <输出目录>
```

默认输出到 `<pdf所在目录>/note/<论文标题>/<论文标题>.md`。

## 本地安装（不使用 npm）

将 `commands/` 目录下的两个文件直接复制到 Claude 命令目录：

```
commands/paper_note.md       →  ~/.claude/commands/paper_note.md
commands/paper_note_step0.py →  ~/.claude/commands/paper_note_step0.py
```

然后手动安装 Python 依赖：

```bash
pip install pymupdf pymupdf4llm
```

## 手动安装 Python 依赖

若自动安装失败，手动运行：

```bash
pip install pymupdf pymupdf4llm
```
