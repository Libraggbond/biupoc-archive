---
title: 'prisma-schema-exposure: Exposed Prisma Database Schema - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: prisma-schema-exposure
published: '2026-05-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/prisma-schema-exposure.yaml
biupoc_url: https://poc.biu.life/ti/FMcAUnmp19-F4v8_tf3hIbyBrSsjI_WdBv155OzHlI9VQvrFEkDNyrKZ7_yjlwV2QGXVJdfM1oehkprl1YUgh-XixOVOKfG4VX8
references:
- https://s4e.io/tools/exposed-prisma-database-schema-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/24659660267
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.4.3
- https://cve.imfht.com/poc_detail/435b399d69477263af6f4bfacadd21215f1a61c8
- https://www.reddit.com/r/node/comments/x5xmpw/does_prisma_expose_your_database_schema_to_the/
- https://github.com/prisma/prisma/issues/26992
---

# prisma-schema-exposure: Exposed Prisma Database Schema - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FMcAUnmp19-F4v8_tf3hIbyBrSsjI_WdBv155OzHlI9VQvrFEkDNyrKZ7_yjlwV2QGXVJdfM1oehkprl1YUgh-XixOVOKfG4VX8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：prisma-schema-exposure
- **收录日期**：2026-05-09
- **PoC 状态**：Public

## 描述

Prisma is a modern ORM extremely popular in the Node.js and TypeScript (Next.js/Express) ecosystems. Developers often accidentally expose the `prisma/` folder in web directories during deployments or Docker builds. This template checks for the exposure of the `schema.prisma` file, which typically contains the complete internal database table definitions, architectures, and the database connection strings (URLs) pointing to AWS RDS, PostgreSQL, or SQLite databases.

## PoC

```yaml
id: prisma-schema-exposure

info:
  name: Exposed Prisma Database Schema - Exposure
  author: Umut ÖZEN
  severity: medium
  description: |
    Prisma is a modern ORM extremely popular in the Node.js and TypeScript (Next.js/Express) ecosystems. Developers often accidentally expose the `prisma/` folder in web directories during deployments or Docker builds. This template checks for the exposure of the `schema.prisma` file, which typically contains the complete internal database table definitions, architectures, and the database connection strings (URLs) pointing to AWS RDS, PostgreSQL, or SQLite databases.
  metadata:
    max-requests: 5
    verified: true
  tags: exposure,prisma,database,config,custom

http:
  - method: GET
    path:
      - "{{BaseURL}}/schema.prisma"
      - "{{BaseURL}}/prisma/schema.prisma"
      - "{{BaseURL}}/src/prisma/schema.prisma"
      - "{{BaseURL}}/db/schema.prisma"
      - "{{BaseURL}}/.prisma/schema.prisma"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'generator'
          - 'datasource '
          - 'provider ='
          - 'model '
        condition: and

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        part: body
        name: db_provider
        regex:
          - 'provider\s*=\s*"([^"]+)"'

      - type: regex
        part: body
        name: db_url
        regex:
          - 'url\s*=\s*(env\([^)]+\)|"[^"]+")'
          - '(?i)postgre(sql|s)?:\/\/[^"\n]+'
          - '(?i)mysql:\/\/[^"\n]+'
          - '(?i)mongodb:\/\/[^"\n]+'
# digest: 4a0a0047304502204ba9c6b0bbe845a94dd5bc9db6834bd5a94b28f5b63ada1d1d462c00d07c93f3022100b2e928fb7f57dd1364f4fe51fd8394462094db4572d2c6f02773e437a25a8a87:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_prisma-schema-exposure-exposed-prisma-database-schema-exposure.yaml`](../../pocs/2026/2026_prisma-schema-exposure-exposed-prisma-database-schema-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/prisma-schema-exposure.yaml
- https://s4e.io/tools/exposed-prisma-database-schema-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/24659660267
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.4.3
- https://cve.imfht.com/poc_detail/435b399d69477263af6f4bfacadd21215f1a61c8
- https://www.reddit.com/r/node/comments/x5xmpw/does_prisma_expose_your_database_schema_to_the/
- https://github.com/prisma/prisma/issues/26992
