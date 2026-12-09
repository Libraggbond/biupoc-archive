---
title: 'exposed-redis: Redis Server - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: redis
product: Redis Server
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/network/exposures/exposed-redis.yaml
biupoc_url: https://poc.biu.life/ti/mOpdbrfsZ-PpxHXDyGIOjOvIuip4vudewrg_t8j6P22IkulNzPM1V3nQwB0GM0198cEzBs68tuiuGp809QTNdsFUHAmcydFBSA
references:
- https://censys.com/blog/databases-exposed-redis/
- https://www.invicti.com/web-application-vulnerabilities/redis-unauthorized-access-vulnerability
- https://pentest-tools.com/vulnerabilities-exploits/redis-server-unauthenticated-access_27165
- https://thehackernews.com/2022/09/over-39000-unauthenticated-redis.html
- https://blogs.jsmon.sh/what-is-redis-unauthenticated-access-ways-to-exploit-examples-and-impact/
- https://github.com/mihneamanolache/redis-exploit
- https://medium.com/@impratikdabhi/exploiting-the-unprotected-how-i-gained-unauthorized-access-to-redis-5070eea7da35
- https://assets.kpmg.com/content/dam/kpmgsites/in/pdf/2022/10/06-october-2022-unauthenticated-redis-instances-exposed-on-the-internet.pdf.coredownload.inline.pdf
- https://www.tenable.com/plugins/nessus/100634
- https://hackviser.com/tactics/pentesting/services/redis
---

# exposed-redis: Redis Server - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mOpdbrfsZ-PpxHXDyGIOjOvIuip4vudewrg_t8j6P22IkulNzPM1V3nQwB0GM0198cEzBs68tuiuGp809QTNdsFUHAmcydFBSA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Redis Server
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Redis server without any required authentication was discovered.

## PoC

```yaml
id: exposed-redis

info:
  name: Redis Server - Unauthenticated Access
  author: pdteam
  severity: high
  description: Redis server without any required authentication was discovered.
  reference:
    - https://redis.io/topics/security
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:C/C:L/I:L/A:N
    cvss-score: 7.2
    cwe-id: CWE-306
  metadata:
    max-request: 2
  tags: network,redis,unauth,exposure,tcp,discovery

tcp:
  - inputs:
      - data: "info\r\nquit\r\n"

    host:
      - "{{Hostname}}"
      - "tls://{{Hostname}}"
    port: 6379,6380
    read-size: 2048

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "redis_version"
      - type: word
        negative: true
        words:
          - "redis_mode:sentinel"
# digest: 490a0046304402205117329cd2548b50010b2f470d99168fc0d5d6cffa361cab1ac56df4e5c864bd02201554237c2521e4ec9209b947f1ccc510af0de65a90f8717ee6c01bc0082caabe:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-redis-redis-server-unauthenticated-access.yaml`](../../pocs/2025/2025_exposed-redis-redis-server-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/network/exposures/exposed-redis.yaml
- https://censys.com/blog/databases-exposed-redis/
- https://www.invicti.com/web-application-vulnerabilities/redis-unauthorized-access-vulnerability
- https://pentest-tools.com/vulnerabilities-exploits/redis-server-unauthenticated-access_27165
- https://thehackernews.com/2022/09/over-39000-unauthenticated-redis.html
- https://blogs.jsmon.sh/what-is-redis-unauthenticated-access-ways-to-exploit-examples-and-impact/
- https://github.com/mihneamanolache/redis-exploit
- https://medium.com/@impratikdabhi/exploiting-the-unprotected-how-i-gained-unauthorized-access-to-redis-5070eea7da35
- https://assets.kpmg.com/content/dam/kpmgsites/in/pdf/2022/10/06-october-2022-unauthenticated-redis-instances-exposed-on-the-internet.pdf.coredownload.inline.pdf
- https://www.tenable.com/plugins/nessus/100634
- https://hackviser.com/tactics/pentesting/services/redis
