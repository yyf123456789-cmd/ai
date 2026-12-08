# CSV Reconciliation Tool

**技术栈**：Python 3.11+、pandas

## Features

- 以指定主键匹配两份 CSV
- 识别新增、删除和字段值变化
- 输出差异明细 CSV
- 输出汇总 JSON
- 支持 UTF-8 与 UTF-8 BOM 文件

## Install

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python reconcile.py --source sample/source.csv --target sample/target.csv --key id --out output
```

Outputs:
- `output/differences.csv`
- `output/summary.json`

## Difference types

- `ADDED`：仅存在于 target
- `REMOVED`：仅存在于 source
- `CHANGED`：主键相同，但至少一个比较字段不同

## Limitations

当前版本面向可放入内存的中小型 CSV 文件。大文件分块处理、Excel、多列复合主键、字段映射和 Web 上传界面可作为后续扩展。
