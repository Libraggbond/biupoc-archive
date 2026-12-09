---
title: 'redis-config: Redis Configuration File - Detect'
cve: ''
severity: 中危
type: ''
vendor: redis
product: Redis Config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/redis-config.yaml
biupoc_url: https://poc.biu.life/ti/IQAYDDQ2h9uCfKmsouOiu7K46Koa8OMs9LxuY9ZKYguV0Vp666N8SZhUiJCnIoxLq13FaYgbvd86oNkpQFPTvt0
references:
- https://www.tenable.com/plugins/was/115119
- https://redis.io/docs/latest/operate/oss_and_stack/management/config/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/redis-config.yaml
---

# redis-config: Redis Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IQAYDDQ2h9uCfKmsouOiu7K46Koa8OMs9LxuY9ZKYguV0Vp666N8SZhUiJCnIoxLq13FaYgbvd86oNkpQFPTvt0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Redis Config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Redis configuration file was detected.

## PoC

```yaml
id: redis-config

info:
  name: Redis Configuration File - Detect
  author: geeknik
  severity: medium
  description: Redis configuration file was detected.
  reference:
    - https://redis.io/docs/manual/config/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
    cpe: cpe:2.3:a:redis:redis:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"redis.conf"
    product: redis
    vendor: redis
  tags: redis,exposure,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/redis.conf"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "bind"
          - "protected-mode"
          - "port "
        condition: and

      - type: word
        part: header
        words:
          - "application/octet-stream"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100b2ad2fd273fe5115ffb32a28f8f3fc0fee7d9a4f6bf455fa4042dc935593f5570221009b423c409f265d9df09c6aa370d0e995f505a658c472554d2f9087639dc36a60:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_redis-config-redis-configuration-file-detect.yaml`](../../pocs/2025/2025_redis-config-redis-configuration-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/redis-config.yaml
- https://www.tenable.com/plugins/was/115119
- https://redis.io/docs/latest/operate/oss_and_stack/management/config/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/redis-config.yaml
