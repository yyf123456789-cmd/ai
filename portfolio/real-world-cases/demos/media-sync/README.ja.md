# Media Sync Simulator

**技術スタック：** Python 3.11+（標準ライブラリのみ）

## 概要

メディアファイル連携を想定し、CSV マニフェストの読込、ファイル存在確認、SHA-256 検証、重複 ID 検出、1 回の処理上限を考慮した送信待ちキュー作成を行います。実際の外部サービスには接続しません。

## マニフェスト

次の列が必要です。

| 列 | 説明 |
|---|---|
| asset_id | リソースの一意 ID |
| path | ローカルファイルパス |
| expected_sha256 | 期待する SHA-256 値（任意） |

サンプルは `sample/manifest.csv` を参照してください。

## 実行

本ディレクトリで実行します。

```bash
python media_sync.py --manifest sample/manifest.csv --limit 2 --out output
```

出力：
- `output/report.csv`：各レコードの検証結果
- `output/summary.json`：ステータス別集計
- `output/queue.csv`：今回の上限内でキューに入ったレコード

## ステータス

READY、MISSING、CHECKSUM_MISMATCH、DUPLICATE_ID、INVALID、DEFERRED_LIMIT に分類します。READY のみを送信待ちキューに追加します。

## テスト

```bash
python -m unittest discover -s tests -v
```

## 設計上のポイントと制限

ファイル名や更新時刻だけに依存せず、SHA-256 で内容を検証します。上限超過や不正データを明示的な状態として残します。本サンプルは実際のアップロード、永続キュー、再送、優先度制御、外部側の表示確認を実装していません。
