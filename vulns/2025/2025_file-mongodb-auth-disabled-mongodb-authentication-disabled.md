---
title: 'file-mongodb-auth-disabled: MongoDB Authentication Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: MongoDB
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/mongodb/file-mongodb-auth-disabled.yaml
biupoc_url: https://poc.biu.life/ti/Yv8ICKXXTHv4gxbLpcs9AeeORbsYPtp25oKJWh1vEuSX1hIdnUrVpqqccQcmlA_Ly_qB16g3J6VWgLGS-WNg6qZC0UtoaEFDbiU
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/mongodb-auth-disabled.yaml
- https://www.mongodb.com/docs/manual/tutorial/enable-authentication/
- https://www.geeksforgeeks.org/mongodb/how-to-enable-authentication-on-mongodb/
- https://stackoverflow.com/questions/49531796/mongodb-authentication-disable-and-enable-issue
- https://www.mongodb.com/docs/manual/core/authentication/
- https://satoricyber.com/mongodb-security/6-mongodb-authentication-features-you-must-know-about/
---

# file-mongodb-auth-disabled: MongoDB Authentication Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Yv8ICKXXTHv4gxbLpcs9AeeORbsYPtp25oKJWh1vEuSX1hIdnUrVpqqccQcmlA_Ly_qB16g3J6VWgLGS-WNg6qZC0UtoaEFDbiU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：MongoDB
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects if MongoDB authentication is disabled or missing in mongod.conf. If 'authorization: enabled' is missing under 'security:', authentication is not enforced.

## PoC

```yaml
id: file-mongodb-auth-disabled

info:
  name: MongoDB Authentication Disabled
  author: pussycat0x
  severity: high
  description: |
    Detects if MongoDB authentication is disabled or missing in mongod.conf. If 'authorization: enabled' is missing under 'security:', authentication is not enforced.
  reference:
    - https://wiki.devsecopsguides.com/docs/checklists/mongodb/
    - https://wiki.devsecopsguides.com/docs/checklists/mongodb/
  metadata:
    verified: true
  tags: file,mongodb,audit,hardening

file:
  - extensions:
      - conf

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "storage"
          - "operationProfiling"
          - "#security"
        condition: and

      - type: word
        words:
          - "authorization: enabled"
        negative: true
# digest: 490a0046304402203908544123052db08fd523dc16090b44c17b03c8012ca0ca49145c22548e49a30220673d23799471c1c3380e7d46b6b38f3abfdbaae0f0f33713e7ecf882c1601ba7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-mongodb-auth-disabled-mongodb-authentication-disabled.yaml`](../../pocs/2025/2025_file-mongodb-auth-disabled-mongodb-authentication-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/mongodb/file-mongodb-auth-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/mongodb-auth-disabled.yaml
- https://www.mongodb.com/docs/manual/tutorial/enable-authentication/
- https://www.geeksforgeeks.org/mongodb/how-to-enable-authentication-on-mongodb/
- https://stackoverflow.com/questions/49531796/mongodb-authentication-disable-and-enable-issue
- https://www.mongodb.com/docs/manual/core/authentication/
- https://satoricyber.com/mongodb-security/6-mongodb-authentication-features-you-must-know-about/
