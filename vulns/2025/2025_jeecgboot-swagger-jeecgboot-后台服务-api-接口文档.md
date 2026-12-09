---
title: 'jeecgboot-swagger: JeecgBoot 后台服务 API 接口文档'
cve: ''
severity: 高危
type: ''
vendor: jeecg
product: jeecgboot-swagger
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/jeecgboot-swagger.yaml
biupoc_url: https://poc.biu.life/ti/7TxHuwYnm2_KsCVwMkqZxD3YOkUwMD0ZiH2QEueYDqDXcYJrbv3SCKsXwr0L04Ylpj8mBCzBZ6rIevUfCzGUV7rodWGZJP3j4vGEaacl4Ch-
references:
- https://admin.gzyzh.com.cn/
- https://comate.baidu.com/zh/page/633ihrbq5tm
- https://blog.csdn.net/qq_41612138/article/details/118380559
- https://oauth.bbwgzc.com/pro/api/
- https://www.cnblogs.com/jeecg158/p/18362412
- https://github.com/jeecgboot/JeecgBoot
- https://help.jeecg.com/java/publish/swagger/
- https://comate.baidu.com/zh/page/635durbq5tm
---

# jeecgboot-swagger: JeecgBoot 后台服务 API 接口文档

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7TxHuwYnm2_KsCVwMkqZxD3YOkUwMD0ZiH2QEueYDqDXcYJrbv3SCKsXwr0L04Ylpj8mBCzBZ6rIevUfCzGUV7rodWGZJP3j4vGEaacl4Ch-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：jeecgboot-swagger
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Jeecg-Boot 后台服务API接口文档

## PoC

```yaml
id: jeecgboot-swagger

info:
  name: JeecgBoot 后台服务 API 接口文档
  author: zan8in
  severity: high
  verified: true
  description: |-
    Jeecg-Boot 后台服务API接口文档
  tags: jeecgboot,swagger
  created: 2024/12/24

rules:
  r0:
    request:
      method: GET
      path: /novat-boot
    expression: response.status == 200 && response.body.ibcontains(b'<title>Swagger-Bootstrap-UI</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_jeecgboot-swagger-jeecgboot-后台服务-api-接口文档.yaml`](../../pocs/2025/2025_jeecgboot-swagger-jeecgboot-后台服务-api-接口文档.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/jeecgboot-swagger.yaml
- https://admin.gzyzh.com.cn/
- https://comate.baidu.com/zh/page/633ihrbq5tm
- https://blog.csdn.net/qq_41612138/article/details/118380559
- https://oauth.bbwgzc.com/pro/api/
- https://www.cnblogs.com/jeecg158/p/18362412
- https://github.com/jeecgboot/JeecgBoot
- https://help.jeecg.com/java/publish/swagger/
- https://comate.baidu.com/zh/page/635durbq5tm
