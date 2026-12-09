---
title: 'mongodb-ops-manager: MongoDB Ops Manager'
cve: ''
severity: 低危
type: ''
vendor: ''
product: MongoDB Ops Manager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/mongodb-ops-manager.yaml
biupoc_url: https://poc.biu.life/ti/7o7wrIZm0iCOMhNH_pdADSwt5MufJpLfKrGucWlWQ5LL35VAMtXA9UaBPdfSnjB4eGCAiiNWOtzk
references:
- https://www.mongodb.com/docs/ops-manager/current/
- https://www.mongodb.com/try/download/ops-manager
- https://www.mongodb.com/products/self-managed/enterprise-advanced/ops-manager
- https://www.geeksforgeeks.org/mongodb/mongodb-ops-manager/
- https://www.mongodb.com/docs/ops-manager/current/core/system-overview/
- https://www.mongodb.com/docs/ops-manager/current/reference/mongodb-compatibility/
- https://www.mongodb.com/docs/ops-manager/current/tutorial/getting-started-with-deployments/
- https://platform.softwareone.com/product/mongodb-ops-manager/PCP-4325-8905
- https://severalnines.com/blog/running-mongodb-ops-manager/
- https://www.scaler.com/topics/mongodb-ops-manager/
---

# mongodb-ops-manager: MongoDB Ops Manager

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7o7wrIZm0iCOMhNH_pdADSwt5MufJpLfKrGucWlWQ5LL35VAMtXA9UaBPdfSnjB4eGCAiiNWOtzk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：MongoDB Ops Manager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

MongoDB Ops Manager is a web-based interface for MongoDB server.

## PoC

```yaml
id: mongodb-ops-manager

info:
  name: MongoDB Ops Manager
  author: dhiyaneshDK
  severity: info
  verified: true
  description: |-
    MongoDB Ops Manager is a web-based interface for MongoDB server.
  reference:
    - https://www.shodan.io/search?query=http.title%3A%22MongoDB+Ops+Manager%22
  tags: panel,mongodb,detect
  created: 2024/01/05

rules:
  r0:
    request:
      method: GET
      path: /account/login
    expression: response.status == 200 && response.body.bcontains(b'MongoDB Ops Manager</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_mongodb-ops-manager-mongodb-ops-manager.yaml`](../../pocs/2025/2025_mongodb-ops-manager-mongodb-ops-manager.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/mongodb-ops-manager.yaml
- https://www.mongodb.com/docs/ops-manager/current/
- https://www.mongodb.com/try/download/ops-manager
- https://www.mongodb.com/products/self-managed/enterprise-advanced/ops-manager
- https://www.geeksforgeeks.org/mongodb/mongodb-ops-manager/
- https://www.mongodb.com/docs/ops-manager/current/core/system-overview/
- https://www.mongodb.com/docs/ops-manager/current/reference/mongodb-compatibility/
- https://www.mongodb.com/docs/ops-manager/current/tutorial/getting-started-with-deployments/
- https://platform.softwareone.com/product/mongodb-ops-manager/PCP-4325-8905
- https://severalnines.com/blog/running-mongodb-ops-manager/
- https://www.scaler.com/topics/mongodb-ops-manager/
