# Legacy Encoding Diagnostic

**技術スタック：** Python 3.11+（標準ライブラリのみ）

## 概要

バイトデータを UTF-8、CP932、Shift_JIS、EUC-JP などの候補文字コードでデコードし、デコード可否と round-trip（一度デコードした文字列を同じ文字コードで再エンコードした際に元のバイト列と一致するか）を確認する読み取り専用ツールです。元ファイルは変更しません。

## 実行

```bash
python diagnose_encoding.py sample/japanese_sample.bin
```

候補を指定する場合：

```bash
python diagnose_encoding.py sample/japanese_sample.bin --encodings utf-8 cp932 shift_jis euc_jp
```

## 出力

- 候補文字コード
- 厳密なデコードが可能か
- round-trip が一致するか
- デコード結果の一部
- デコードまたはエンコード時のエラー

JSON ファイルにも保存できます。

```bash
python diagnose_encoding.py sample/japanese_sample.bin --json output/report.json
```

## テスト

```bash
python -m unittest discover -s tests -v
```

## 調査時の注意

round-trip が一致しても、正しい文字コードを一意に特定できるとは限りません。送信元・受信先の仕様、HTTP Content-Type、メールヘッダー、DB 文字セット、アプリケーションの変換処理と合わせて判断してください。元データの保全を優先し、調査前にエディターで再保存しないでください。
