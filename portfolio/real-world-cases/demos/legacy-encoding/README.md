# Legacy Encoding Diagnostic

**日本語版：** [Legacy Encoding Diagnostic（日本語）](./README.ja.md)

**技术栈：** Python 3.11+（仅标准库）

## 目标

提供一个只读字符编码诊断工具，帮助比较同一份字节数据在 UTF-8、CP932、Shift_JIS、EUC-JP 等常见编码下的解码结果，并检查重新编码后的字节是否与原始内容一致。

工具不会自动覆盖或修改原始文件。

## 运行

```bash
python diagnose_encoding.py sample/japanese_sample.bin
```

也可以指定候选编码：

```bash
python diagnose_encoding.py sample/japanese_sample.bin --encodings utf-8 cp932 shift_jis euc_jp
```

## 输出说明

- 是否能严格解码
- 解码后的文本预览
- 是否能按同一编码重新编码并与原始字节完全一致（round-trip）

注意：round-trip 成功不代表该编码一定是业务上正确的编码。多个编码可能对同一字节序列都能解码，仍需结合发送端、接收端和协议约定判断。

## 测试

```bash
python -m unittest discover -s tests -v
```

## 排查建议

1. 保留原始字节，不要先用编辑器另存为。
2. 明确数据在哪一层从字符转换为字节，以及在哪一层重新解码。
3. 对比正常样本和异常样本的字节序列。
4. 检查 HTTP Content-Type、邮件头、数据库字符集和应用默认编码。
5. 确认每次转换使用的编码一致，避免重复解码或错误转码。

## 日本語概要

UTF-8、CP932、Shift_JIS、EUC-JP など複数の文字コード候補でバイト列を読み取り、デコード可否と round-trip の一致を確認する読み取り専用ツールです。元ファイルは変更しません。

```bash
python diagnose_encoding.py sample/japanese_sample.bin
python -m unittest discover -s tests -v
```

round-trip が成功しても文字コードを一意に特定できるとは限りません。送信側・受信側の仕様、HTTP／メールヘッダー、DB の文字セットなどと合わせて判断してください。
