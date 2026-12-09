---
title: 'pgsql-version-detect: Postgresql Version - Detect'
cve: ''
severity: 高危
type: ''
vendor: postgresql
product: Postgresql
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/enumeration/pgsql/pgsql-version-detect.yaml
biupoc_url: https://poc.biu.life/ti/3abidDym4E4ZdoCGfgr806UYHEgJfUW7Bw7669cO2gP8DeptGZ5bGqKovU8LpNe-RSJnKtU-og84zwf1V_yTdw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/network/detection/pgsql/pgsql-version-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://www.tenable.com/plugins/nessus/63346
- https://projectdiscovery.io/blog/nuclei-templates-v9-8-0-a-leap-forward-in-network-security-scanning
---

# pgsql-version-detect: Postgresql Version - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3abidDym4E4ZdoCGfgr806UYHEgJfUW7Bw7669cO2gP8DeptGZ5bGqKovU8LpNe-RSJnKtU-og84zwf1V_yTdw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Postgresql
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detect Postgresql Version.

## PoC

```yaml
id: pgsql-version-detect

info:
  name: Postgresql Version - Detect
  author: pussycat0x
  severity: high
  description: |
    Detect Postgresql Version.
  reference:
    - https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/SQL%20Injection/PostgreSQL%20Injection.md#postgresql-version
  metadata:
    verified: true
    max-request: 8
    shodan-query: "product:\"PostgreSQL\""
  tags: js,network,postgresql,enum,authenticated,discovery

javascript:
  - pre-condition: |
      isPortOpen(Host,Port);
    code: |
      const postgres = require('nuclei/postgres');
      const client = new postgres.PGClient;
      connected =  client.ExecuteQuery(Host, Port, User, Pass, Db, "select version();");
      Export(connected);

    args:
      Host: "{{Host}}"
      Port: 5432
      User: "{{usernames}}"
      Pass: "{{password}}"
      Db: "{{database}}"

    payloads:
      usernames:
        - postgres
        - admin
      password:
        - postgres
        -
        - 123
        - amber
      database:
        - postgres

    attack: clusterbomb

    extractors:
      - type: json
        json:
          - '.Rows[0].version'
# digest: 490a004630440220352e247ec1bc262fe5d7f01e8abaf57b1c9998070954f0153873e35d7169a6b502206d73b56b95c7c21c380eae96869fbc3c842b7e6255a7b429efc2afee2eb7a283:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pgsql-version-detect-postgresql-version-detect.yaml`](../../pocs/2025/2025_pgsql-version-detect-postgresql-version-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/enumeration/pgsql/pgsql-version-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/network/detection/pgsql/pgsql-version-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://www.tenable.com/plugins/nessus/63346
- https://projectdiscovery.io/blog/nuclei-templates-v9-8-0-a-leap-forward-in-network-security-scanning
