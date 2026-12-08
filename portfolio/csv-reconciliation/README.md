# CSV Reconciliation Tool

**日本語版：** [CSV Reconciliation Tool（日本語）](./README.ja.md)

**技术栈**：Python 3.11+、pandas

## 功能

- 以指定业务主键匹配两份 CSV
- 识别新增（ADDED）、缺失（REMOVED）和字段变化（CHANGED）
- 输出逐字段差异明细 CSV
- 输出汇总 JSON
- 支持 UTF-8 与 UTF-8 BOM 文件
- 对空主键、重复主键和缺少主键列进行显式报错

## 安装

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## 运行

```bash
python reconcile.py --source sample/source.csv --target sample/target.csv --key id --out output
```

输出：
- `output/differences.csv`
- `output/summary.json`

## 测试

```bash
python -m unittest discover -s tests -v
```

测试覆盖新增、缺失、字段变化、重复主键、空主键和主键列缺失等情况。

## 差异分类

| 类型 | 含义 |
|---|---|
| ADDED | 仅存在于 target |
| REMOVED | 仅存在于 source |
| CHANGED | 主键相同，但至少一个共有字段不同 |

主键重复时程序会停止并报错，不会自行选择其中一条记录，以免对账结果产生歧义。仅比较两侧共有字段；独有字段会写入汇总信息。

## 处理方法

1. 以字符串读取 CSV，避免编号、前导零等被自动转换。
2. 检查主键列、空值和重复值。
3. 按主键集合识别新增与缺失。
4. 对共有主键逐字段比较。
5. 输出可复核的差异明细和汇总结果。

## 限制

当前版本面向可放入内存的中小型 CSV 文件。大文件分块处理、Excel、多列复合主键、字段映射、空白标准化及 Web 上传界面可作为后续扩展。

## 日本語概要

2 つの CSV を業務キーで照合し、追加・欠落・項目差異を抽出する Python ツールです。重複キーや空キーは曖昧な照合を避けるためエラーとして扱います。

```bash
pip install -r requirements.txt
python reconcile.py --source sample/source.csv --target sample/target.csv --key id --out output
python -m unittest discover -s tests -v
```

UTF-8 / UTF-8 BOM に対応しています。現状はメモリに収まる中小規模 CSV を対象としています。
