---
title: 'unauth-redis-insight: RedisInsight - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: redis
product: RedisInsight
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-redis-insight.yaml
biupoc_url: https://poc.biu.life/ti/2QYJQw3SJzXw00bMehPfrMXLVNXi9XDKtM7SaLIx2IBl8B5h0NyGGODBMCRx7Je24W_HIjV_HS7nD21zl2h_dvs9jRc7sQdO6w
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-redis-insight.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.2
- https://s4e.io/tools/redisinsight-unauthenticated-access-scanner
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities
- https://blog.detectify.com/product-updates/recently-added-crowdsourced-vulnerabilities-november-2023/
- https://odysee.com/hacking-pills-35-redisinsight/f21b5dade57bc993c64a5f8bae87297f444f02b1
- https://www.youtube.com/watch?v=tqyiGtb-YYU
---

# unauth-redis-insight: RedisInsight - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2QYJQw3SJzXw00bMehPfrMXLVNXi9XDKtM7SaLIx2IBl8B5h0NyGGODBMCRx7Je24W_HIjV_HS7nD21zl2h_dvs9jRc7sQdO6w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：RedisInsight
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

RedisInsight was able to be accessed because no authentication was required.

## PoC

```yaml
id: unauth-redis-insight

info:
  name: RedisInsight - Unauthenticated Access
  author: ggranjus
  severity: high
  description: |
    RedisInsight was able to be accessed because no authentication was required.
  reference:
    - https://redis.com/redis-enterprise/redis-insight/
  metadata:
    verified: 'true'
    max-request: 1
    shodan-query: title:"RedisInsight"
  tags: redis,redisinsight,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>RedisInsight</title>"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d7ef3da3fa5da57df356819b8a42021af5f9c646bbaa6991c6b516c69267a73a022100884f38662cbeaa032b77b1f0ee147829d23c94c7af1772a68423b1f1b104715c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-redis-insight-redisinsight-unauthenticated-access.yaml`](../../pocs/2025/2025_unauth-redis-insight-redisinsight-unauthenticated-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-redis-insight.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.2
- https://s4e.io/tools/redisinsight-unauthenticated-access-scanner
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities
- https://blog.detectify.com/product-updates/recently-added-crowdsourced-vulnerabilities-november-2023/
- https://odysee.com/hacking-pills-35-redisinsight/f21b5dade57bc993c64a5f8bae87297f444f02b1
- https://www.youtube.com/watch?v=tqyiGtb-YYU
