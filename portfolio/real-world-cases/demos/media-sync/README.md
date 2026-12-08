# Media Sync Simulator

**日本語版：** [Media Sync Simulator（日本語）](./README.ja.md)

**技术栈：** Python 3.11+（仅标准库）

## 目标

模拟企业系统中媒体文件的变更检查、完整性校验、重复识别和每日发送额度控制。该项目只处理本地合成清单与测试文件，不连接任何真实外部平台。

## 输入清单

CSV 必须包含：

| 字段 | 说明 |
|---|---|
| asset_id | 资源唯一编号 |
| path | 本地文件路径 |
| expected_sha256 | 预期 SHA-256，可为空 |

示例见 `sample/manifest.csv`。

## 运行

```bash
python media_sync.py --manifest sample/manifest.csv --limit 2 --out output
```

输出：
- `output/report.csv`：逐条检查结果
- `output/summary.json`：分类汇总
- `output/queue.csv`：本次额度内可进入发送队列的资源

## 分类规则

- READY：文件存在且校验通过
- MISSING：文件不存在
- CHECKSUM_MISMATCH：实际 SHA-256 与预期不一致
- DUPLICATE_ID：清单中资源编号重复
- INVALID：资源编号或路径等必要字段无效
- DEFERRED_LIMIT：文件有效，但超出本次发送额度

只有 READY 记录会进入待发送队列。额度按清单顺序分配，实际业务中应改为明确的优先级和公平调度策略。

## 测试

```bash
python -m unittest discover -s tests -v
```

## 设计要点

- 通过内容哈希检查文件完整性，而不是仅依赖文件名或更新时间。
- 将资源识别、文件校验和额度控制拆分为独立步骤。
- 对无效记录和超额度记录保留明确状态，避免静默丢弃。
- 该示例不执行真实文件上传，也不模拟外部平台的最终展示状态。

## 日本語概要

画像などのメディアファイル連携を想定し、マニフェストの読込、SHA-256 検証、重複 ID 検出、送信上限による保留処理を行う Python サンプルです。外部サービスへの接続や実ファイルのアップロードは行いません。

```bash
python media_sync.py --manifest sample/manifest.csv --limit 2 --out output
python -m unittest discover -s tests -v
```

実運用では、再送制御、優先順位、永続キュー、監査ログ、外部応答との照合が別途必要です。
