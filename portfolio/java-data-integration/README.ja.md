# Java Data Integration Demo

**技術スタック：** Java 17、Spring Boot 3、Spring Web、Bean Validation、Spring Data JPA、H2、Maven

## 概要

外部システムから業務データを受信する REST API のサンプルです。入力値検証、外部業務キーによる重複登録防止、DB 一意制約による同時リクエスト対策を実装しています。

## 機能

- `POST /api/v1/records)：1 件のデータを登録
- 必須項目、文字数、金額の入力検証
- `externalId` による重複登録防止
- 新規登録は HTTP 201、重複要求は HTTP 200
- DB の一意制約を同時実行時の最終防御として使用
- H2 インメモリ DB を使用

## 実行環境・起動

JDK 17 以上、Maven 3.8 以上が必要です。

```bash
mvn spring-boot:run
```

リクエスト例：

```bash
curl -i -X POST http://localhost:8080/api/v1/records \
  -H "Content-Type: application/json" \
  -d '{"externalId":"DEMO-1001","name":"Sample Item","amount":125.50}'
```

同じ `externalId` で再送すると、2 回目は `DUPLICATE` として処理され、レコードは重複登録されません。

## テスト

```bash
mvn test
```

正常登録、重複要求、入力不正（HTTP 400）を確認します。

## 設計上のポイント

1. API 層でリクエスト形式と入力値を検証します。
2. Repository 層で永続化と一意キー検索を行います。
3. 事前存在確認で通常の重複要求に応答し、DB 一意制約で競合時の重複登録を防ぎます。
4. 初回登録と重複要求を異なる HTTP ステータスで返します。

## 本番利用に向けた追加事項

本サンプルは最小構成です。実運用には認証、冪等キーの有効期間、同一キーで異なる内容が届いた場合の扱い、トランザクション、再試行、監査ログ、監視、Oracle 接続および負荷試験が必要です。H2 の挙動は Oracle と同一ではありません。
