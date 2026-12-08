# Java Data Integration Demo

**日本語版：** [Java Data Integration Demo（日本語）](./README.ja.md)

**技术栈**：Java 17、Spring Boot 3、Spring Web、Bean Validation、Spring Data JPA、H2、Maven

## 场景

模拟企业系统接收外部业务记录的 API。服务端对请求进行字段校验，使用外部业务键防止重复写入，并通过数据库唯一约束处理并发情况下的重复请求。

## 功能

- `POST /api/v1/records`：接收单条记录
- Bean Validation：必填、长度及金额范围校验
- `externalId` 唯一约束：防止重复写入
- 明确区分新建（HTTP 201）与重复请求（HTTP 200）
- 数据库唯一约束作为并发场景下的最终保护
- H2 内存数据库，启动时自动建表

## 运行环境

- JDK 17+
- Maven 3.8+

启动：

```bash
mvn spring-boot:run
```

请求示例：

```bash
curl -i -X POST http://localhost:8080/api/v1/records \
  -H "Content-Type: application/json" \
  -d '{"externalId":"DEMO-1001","name":"Sample Item","amount":125.50}'
```

重复提交相同的 `externalId`，第二次请求返回 `DUPLICATE`，不会再次插入。

## 自动化测试

```bash
mvn test
```

测试覆盖：正常新增、重复请求不产生第二条记录、非法请求参数返回 HTTP 400。

## 设计说明

1. API 层负责请求格式与字段校验。
2. Repository 层负责数据持久化和唯一键查询。
3. 应用先执行存在性检查，改善普通重复请求的响应；数据库唯一约束负责并发竞态下的最终一致性保护。
4. 重复请求与首次创建使用不同 HTTP 状态码，便于调用方区分处理结果。

## API 字段

| 字段 | 类型 | 规则 |
|---|---|---|
| externalId | string | 必填，最长 80 |
| name | string | 必填，最长 200 |
| amount | decimal | 必填，不小于 0 |

## 限制与生产化工作

当前是最小可运行演示。生产环境还需考虑请求认证、幂等键有效期、请求内容冲突检测、事务边界、重试策略、审计日志、指标监控、Oracle 适配及容量测试。H2 不代表 Oracle 的 SQL 或锁行为。

## 日本語概要

外部システムから受信した業務データを REST API で登録するサンプルです。入力検証、外部キーによる重複登録防止、DB の一意制約による競合対策を実装しています。

- 起動：`mvn spring-boot:run`
- テスト：`mvn test`
- API：`POST /api/v1/records`
- 新規登録：HTTP 201、重複要求：HTTP 200、入力不正：HTTP 400

本サンプルは学習・技術説明用です。本番利用には認証、監査、監視、再試行設計、Oracle での検証などが必要です。
