# Java Data Integration Demo

**技术栈**：Java 17、Spring Boot 3、Spring Web、Spring Data JPA、H2、Maven

## Scenario

模拟一个企业内部数据接入服务：外部系统通过 REST API 提交记录，服务端校验必填字段，并通过业务唯一键实现重复请求保护。

## Implemented in this starter

- REST API：`POST /api/v1/records`
- 请求字段校验
- 基于 `externalId` 的幂等判断
- H2 内存数据库与 JPA 持久化
- 统一的成功 / 重复 / 参数错误响应

## Run

Requires JDK 17+ and Maven 3.8+.

```bash
mvn spring-boot:run
```

提交示例：

```bash
curl -X POST http://localhost:8080/api/v1/records \
  -H "Content-Type: application/json" \
  -d '{"externalId":"EXT-10001","name":"Sample Property","amount":128000}'
```

重复提交相同 `externalId` 时返回重复结果，不会再次插入。

## API

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/v1/records | 接收一条外部记录 |

## Next improvements

- 批量导入与批次状态查询
- 可配置重试队列与死信处理
- Oracle 数据库适配
- OpenAPI 文档、集成测试、Docker Compose
- 结构化日志、指标监控与审计

## Disclaimer

这是用于展示核心设计思路的最小演示服务，不是完整的生产级集成平台。
