---
title: 'mongod-exposure: MongoD Server - Exposure'
cve: ''
severity: 低危
type: ''
vendor: mongodb
product: mongod
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mongod-exposure.yaml
biupoc_url: https://poc.biu.life/ti/H-gnGWwu_E30l2tW618UIUzXCNOV0IGQFkdOu3niyJd1T9TcyO7LulGrBgFoYQyZdmsFePd0Drdg
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-14847
- https://www.vectra.ai/blog/cve-2025-14847-mongobleed-in-the-wild-identifying-mongodb-exposure-and-exploitation-with-network-metadata
- https://www.bitsight.com/blog/critical-vulnerability-alert-cve-2025-14847-mongodb-mongobleed
- https://www.shadowserver.org/what-we-do/network-reporting/open-mongodb-report/
- https://unit42.paloaltonetworks.com/mongobleed-cve-2025-14847/
- https://www.wiz.io/blog/mongobleed-cve-2025-14847-exploited-in-the-wild-mongodb
- https://www.runzero.com/blog/mongodb/
- https://jira.mongodb.org/browse/SERVER-115508
- https://www.mongodb.com/docs/manual/administration/security-checklist/
- https://fieldeffect.com/blog/mongodb-vulnerability-exposes-server-memory-to-unauthenticated-attacks
---

# mongod-exposure: MongoD Server - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H-gnGWwu_E30l2tW618UIUzXCNOV0IGQFkdOu3niyJd1T9TcyO7LulGrBgFoYQyZdmsFePd0Drdg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：mongod
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: mongod-exposure

info:
  name: MongoD Server - Exposure
  author: DhiyaneshDk
  severity: low
  classification:
    cpe: cpe:2.3:a:mongodb:mongodb:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: mongodb
    product: mongodb
    shodan-query: html:"mongod"
  tags: mongod,exposure,info-leak,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>mongod"
          - "List all commands"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100c907f5dd3c0c0e558a164d29a57cca5aa83fe8cf5d3d5e0256130b93bc65755902200b91fcfd86c850d3a7335f33f4623da2df5133cc480515d204a9e6b0bf40af2b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mongod-exposure-mongod-server-exposure.yaml`](../../pocs/2025/2025_mongod-exposure-mongod-server-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mongod-exposure.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2025-14847
- https://www.vectra.ai/blog/cve-2025-14847-mongobleed-in-the-wild-identifying-mongodb-exposure-and-exploitation-with-network-metadata
- https://www.bitsight.com/blog/critical-vulnerability-alert-cve-2025-14847-mongodb-mongobleed
- https://www.shadowserver.org/what-we-do/network-reporting/open-mongodb-report/
- https://unit42.paloaltonetworks.com/mongobleed-cve-2025-14847/
- https://www.wiz.io/blog/mongobleed-cve-2025-14847-exploited-in-the-wild-mongodb
- https://www.runzero.com/blog/mongodb/
- https://jira.mongodb.org/browse/SERVER-115508
- https://www.mongodb.com/docs/manual/administration/security-checklist/
- https://fieldeffect.com/blog/mongodb-vulnerability-exposes-server-memory-to-unauthenticated-attacks
