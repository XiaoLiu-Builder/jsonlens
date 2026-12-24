<div align="center">

# jsonlens

**命令行校验、美化、取值和分析 JSON / JSONL，零依赖。**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Cross%20Platform-lightgrey.svg)](#)
[![Status](https://img.shields.io/badge/status-MVP-orange.svg)](#roadmap)

[English](./README.md) · [简体中文](./README.zh-CN.md)

</div>

## 为什么需要

JSON 和 JSONL 常见于配置文件、接口响应、日志、导出数据和数据转储，但你通常只需要一个快速答案：*这合法吗？*、*这个嵌套字段是什么？*、*里面有哪些键和类型？* 每次都开编辑器或临时写脚本都很慢。

**jsonlens** 是一个小型本地 CLI：校验 JSON 和 JSONL、美化文档、按点路径读取嵌套结构、统计键数量、深度和类型分布。能自动识别 JSONL，并按行号报告错误。纯标准库，离线、私有。

## 功能一览

```text
$ jsonlens get config.json database.connections.0.host
"db.internal"

$ jsonlens stats events.jsonl
{
  "rows": 1204,
  "keys": ["event", "user_id", "ts"],
  "max_depth": 4,
  "types": {"string": 3, "number": 1, "object": 1}
}
```

- **校验** — 单个 JSON 文档，或 JSONL（每行一个对象）；非法行按行号报告。
- **美化** — 用统一的两空格缩进重新格式化文档。
- **点路径取值** — `get a.b.0` 读取嵌套对象和列表索引。
- **结构分析** — JSON 统计键数、最大深度和类型分布；JSONL 汇总各行字段并集。
- **自动识别** — 非合法 JSON 时自动回退为 JSONL 诊断。
- **离线私有** — 全部本地运行，文件不外传。
- **零硬依赖** — 仅使用 Python 标准库。

## 快速开始

> 需要 Python 3.11+。

### 从源码安装

```bash
git clone https://github.com/XiaoLiu-Builder/jsonlens.git
cd jsonlens
pip install -e .
```

### 免安装运行

```bash
set PYTHONPATH=src
python -m jsonlens validate config.json
```

## 命令说明

| 命令 | 作用 |
|---|---|
| `jsonlens validate <file>` | 检查文件是否为合法 JSON。 |
| `jsonlens validate <file> --jsonl` | 按 JSONL 解析并报告非法行。 |
| `jsonlens pretty <file>` | 美化输出 JSON 文档。 |
| `jsonlens get <file> a.b.0` | 按点路径取值（对象键 + 列表索引）。 |
| `jsonlens stats <file>` | 统计键、深度和类型分布（JSON 或 JSONL）。 |

## 路径语法

| 片段 | 含义 |
|---|---|
| `key` | 对象键，如 `database` |
| `0`、`1`、… | 列表索引，如 `connections.0` |
| `a.b.0.host` | 穿越对象和列表的嵌套链 |

## 路线图

- [ ] 两份 JSON 文档差异对比
- [ ] 嵌套对象扁平化 / 还原
- [ ] 按字段条件筛选 JSONL 行
- [ ] 彩色输出与 JSON Schema 校验提示
- [ ] 支持标准输入，可管道接入响应

## 参与贡献

欢迎提交 Issue 和 PR。请优先保持标准库优先原则：引入新的硬依赖需要充分理由。

## 许可证

[MIT](./LICENSE)
