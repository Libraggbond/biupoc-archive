---
title: 'file-mongodb-audit-log-disabled: MongoDB Audit Logging Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: MongoDB
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/mongodb/file-mongodb-audit-log-disabled.yaml
biupoc_url: https://poc.biu.life/ti/maxKuRlWraz9wU0mfYyV6xEAlBBPUsMuOg1GRy-jFd1NAWPDQ6j_dyL2KPq6BkJ9d2HWRh8o1rDGTbujx0cRJxEWaC0SCKEwoCxTRhY
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nuclei-templates.com/vulnerability/dast/
- https://www.mongodb.com/docs/manual/tutorial/configure-auditing/
- https://www.mongodb.com/docs/manual/core/auditing/
- https://oneuptime.com/blog/post/2026-03-31-mongodb-audit-logging/view
- https://severalnines.com/blog/audit-logging-mongodb/
- https://satoricyber.com/mongodb-security/mongodb-auditing-a-practical-guide/
---

# file-mongodb-audit-log-disabled: MongoDB Audit Logging Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/maxKuRlWraz9wU0mfYyV6xEAlBBPUsMuOg1GRy-jFd1NAWPDQ6j_dyL2KPq6BkJ9d2HWRh8o1rDGTbujx0cRJxEWaC0SCKEwoCxTRhY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：MongoDB
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensures MongoDB audit logging is enabled.

## PoC

```yaml
id: file-mongodb-audit-log-disabled

info:
  name: MongoDB Audit Logging Disabled
  author: pussycat0x
  severity: high
  description: |
    Ensures MongoDB audit logging is enabled.
  remediation: |
    Set 'auditLog.destination: file' and specify 'path' in /etc/mongod.conf.
  reference:
    - https://wiki.devsecopsguides.com/docs/checklists/mongodb/
    - https://www.mongodb.com/docs/manual/tutorial/configure-audit-filters/
  metadata:
    verified: true
  tags: mongodb,audit,file,hardening

file:
  - extensions:
      - conf

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "storage"
          - "operationProfiling"
        condition: and

      - type: word
        words:
          - "#auditLog:"
        negative: true
# digest: 4b0a00483046022100a4be753f2dc7c1f5c4b18050de59a9a32dc957c481069498f17be2ae183ac352022100f8541ba8aa5f2bff0d8fcaac9815ee649d1ef65fbbea50890d69290510cd0843:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-mongodb-audit-log-disabled-mongodb-audit-logging-disabled.yaml`](../../pocs/2025/2025_file-mongodb-audit-log-disabled-mongodb-audit-logging-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/mongodb/file-mongodb-audit-log-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nuclei-templates.com/vulnerability/dast/
- https://www.mongodb.com/docs/manual/tutorial/configure-auditing/
- https://www.mongodb.com/docs/manual/core/auditing/
- https://oneuptime.com/blog/post/2026-03-31-mongodb-audit-logging/view
- https://severalnines.com/blog/audit-logging-mongodb/
- https://satoricyber.com/mongodb-security/mongodb-auditing-a-practical-guide/
