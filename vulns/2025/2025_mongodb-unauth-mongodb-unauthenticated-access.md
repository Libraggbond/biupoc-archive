---
title: 'mongodb-unauth: MongoDB - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: mongodb
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/mongodb-unauth.yaml
biupoc_url: https://poc.biu.life/ti/5B0gylsDdSQsocQgEEUVbD6-Xl5iKYdJjv5Fx4n9Gj8emnNDuqOC4PQcRfG4Vu8TFzMb2AdyIWAWppUHIGzWCWZw
references:
- https://www.virtuesecurity.com/kb/unauthenticated-mongodb-attack-and-defense/
- https://greedybucks.medium.com/accessing-unauthenticated-mongodb-database-using-shodan-e62acc4a2922
- https://infosecwriteups.com/unauthenticated-access-to-mongodb-database-of-oracle-corporation-d825c271267a
- https://fieldeffect.com/blog/mongodb-vulnerability-exposes-server-memory-to-unauthenticated-attacks
- https://thehackernews.com/2025/12/new-mongodb-flaw-lets-unauthenticated.html
- https://unit42.paloaltonetworks.com/mongobleed-cve-2025-14847/
- https://mongodb.com/company/blog/news/mongodb-server-security-update-december-2025
- https://www.reddit.com/r/sysadmin/comments/1pw913t/mongodb_unauth_exploit_released_patch_immediately/
- https://github.com/projectdiscovery/nuclei-templates/issues/7575
- https://github.com/myh0st/scripts/blob/master/check-mongodb-unauth.py
---

# mongodb-unauth: MongoDB - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5B0gylsDdSQsocQgEEUVbD6-Xl5iKYdJjv5Fx4n9Gj8emnNDuqOC4PQcRfG4Vu8TFzMb2AdyIWAWppUHIGzWCWZw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：mongodb
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

MongoDB was able to be accessed with no password. Note that MongoDB does not require a password by default.

## PoC

```yaml
id: mongodb-unauth

info:
  name: MongoDB - Unauthenticated Access
  author: pdteam
  severity: high
  description: MongoDB was able to be accessed with no password. Note that MongoDB does not require a password by default.
  remediation: Enable Authentication in MongoDB
  reference:
    - https://github.com/orleven/Tentacle
    - https://book.hacktricks.wiki/en/network-services-pentesting/27017-27018-mongodb.html
    - https://www.mongodb.com/features/mongodb-authentication
  metadata:
    max-request: 1
  tags: network,mongodb,unauth,misconfig,tcp,vuln
tcp:
  - inputs:
      - data: 480000000200000000000000d40700000000000061646d696e2e24636d6400000000000100000021000000026765744c6f670010000000737461727475705761726e696e67730000
        type: hex

    host:
      - "{{Hostname}}"
    port: 27017

    read-size: 2048
    matchers:
      - type: word
        words:
          - "totalLinesWritten"
# digest: 490a0046304402204c8b092b54d321bd00931e58c377335e7e5aa70a3b38100639f494a67351424e02204e9a3a9cdd0c0307db7b87ecfe493d8d47cd32c0b54eec1d3f28fefaa8a246dc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mongodb-unauth-mongodb-unauthenticated-access.yaml`](../../pocs/2025/2025_mongodb-unauth-mongodb-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/mongodb-unauth.yaml
- https://www.virtuesecurity.com/kb/unauthenticated-mongodb-attack-and-defense/
- https://greedybucks.medium.com/accessing-unauthenticated-mongodb-database-using-shodan-e62acc4a2922
- https://infosecwriteups.com/unauthenticated-access-to-mongodb-database-of-oracle-corporation-d825c271267a
- https://fieldeffect.com/blog/mongodb-vulnerability-exposes-server-memory-to-unauthenticated-attacks
- https://thehackernews.com/2025/12/new-mongodb-flaw-lets-unauthenticated.html
- https://unit42.paloaltonetworks.com/mongobleed-cve-2025-14847/
- https://mongodb.com/company/blog/news/mongodb-server-security-update-december-2025
- https://www.reddit.com/r/sysadmin/comments/1pw913t/mongodb_unauth_exploit_released_patch_immediately/
- https://github.com/projectdiscovery/nuclei-templates/issues/7575
- https://github.com/myh0st/scripts/blob/master/check-mongodb-unauth.py
