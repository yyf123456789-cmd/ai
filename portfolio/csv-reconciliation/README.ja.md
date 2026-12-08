# CSV Reconciliation Tool

**技術スタック：** Python 3.11+、pandas

## 概要

2 つの CSV ファイルを業務キーで照合し、追加・欠落・項目差異を抽出するツールです。

## 主な機能

- 指定した主キーで 2 ファイルを照合
- ADDED、REMOVED、CHANGED を分類
- 項目単位の差分 CSV と集計 JSON を出力
- UTF-8 / UTF-8 BOM に対応
- 主キー列の欠落、空キー、重複キーを検出

## セットアップ

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## 実行

```bash
python reconcile.py --source sample/source.csv --target sample/target.csv --key id --out output
```

出力ファイル：
- `output/differences.csv`
- `output/summary.json`

## テスト

```bash
python -m unittest discover -s tests -v
```

追加、欠落、項目変更、重複キー、空キー、主キー列欠落をテストします。

## 差分の定義

| 分類 | 意味 |
|---|---|
| ADDED | target のみに存在 |
| REMOVED | source のみに存在 |
| CHANGED | 同じキーだが 1 つ以上の項目が異なる |

重複キーは照合結果が曖昧になるため、任意の 1 件を選択せずエラーとして停止します。比較対象は両ファイルに共通する項目です。

## 制限事項

現状はメモリに収まる中小規模 CSV を対象としています。大容量ファイルの分割処理、Excel、複合キー、項目マッピング、Web UI は未実装です。
