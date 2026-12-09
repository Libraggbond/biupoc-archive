---
title: 'wordpress-db-repair: Wordpress DB Repair Exposed'
cve: ''
severity: 低危
type: ''
vendor: wordpress
product: wordress db repair
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wordpress-db-repair.yaml
biupoc_url: https://poc.biu.life/ti/oy0MjSQj8Y26O6u3biz7OV_lHyVJYjf3T0rRJrNWKlQEYBJ3ur14io2WG8_oZnl5IT9tFQ9yLQB5gFtoN9c
references:
- https://docs.escape.tech/documentation/reference/vulnerabilities/wordpress_db_repair/
- https://docs.horizon3.ai/knowledge_base/weaknesses/H3-2025-0022/
- https://hackerone.com/reports/2786591
- https://leakix.net/host/62.138.24.57
- https://docs.horizon3.ai/knowledge_base/weaknesses/
---

# wordpress-db-repair: Wordpress DB Repair Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oy0MjSQj8Y26O6u3biz7OV_lHyVJYjf3T0rRJrNWKlQEYBJ3ur14io2WG8_oZnl5IT9tFQ9yLQB5gFtoN9c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：wordress db repair
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Discover enabled Wordpress repair page.

## PoC

```yaml
id: wordpress-db-repair

info:
  name: Wordpress DB Repair Exposed
  author: _C0wb0y_
  severity: low
  description: Discover enabled Wordpress repair page.
  metadata:
    max-request: 1
  tags: wordpress,config,fpd,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wp-admin/maint/repair.php"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>WordPress"

      - type: status
        status:
          - 200

      - type: word
        words:
          - "define"
          - "WP_ALLOW_REPAIR"
          - "true"
        condition: and
        negative: true
# digest: 4a0a00473045022100ffe3639cd935b6ceda7e6448bf8d5fef61239eb716d40bfbaf9015bbbeab8153022045f7384c5f00039c364c3647cf25b9b3115e2b04893b3df715c17cba4f4cb9da:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wordpress-db-repair-wordpress-db-repair-exposed.yaml`](../../pocs/2025/2025_wordpress-db-repair-wordpress-db-repair-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wordpress-db-repair.yaml
- https://docs.escape.tech/documentation/reference/vulnerabilities/wordpress_db_repair/
- https://docs.horizon3.ai/knowledge_base/weaknesses/H3-2025-0022/
- https://hackerone.com/reports/2786591
- https://leakix.net/host/62.138.24.57
- https://docs.horizon3.ai/knowledge_base/weaknesses/
