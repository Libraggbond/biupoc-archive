---
title: 'nginx-shards: NGINX Shards Disclosure'
cve: ''
severity: 中危
type: ''
vendor: f5
product: nginx
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/nginx-shards.yaml
biupoc_url: https://poc.biu.life/ti/titH74zOCv0JbUzOxfQPJjYXNbcUkZQBBOTBEjnxcsrMqmBWvhdEas9PxLTGMD19bj1YK7AOhYHW
references:
- https://s4e.io/tools/nginx-shards-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.5.0
---

# nginx-shards: NGINX Shards Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/titH74zOCv0JbUzOxfQPJjYXNbcUkZQBBOTBEjnxcsrMqmBWvhdEas9PxLTGMD19bj1YK7AOhYHW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：nginx
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

NGINX internal information, shards page exposed.

## PoC

```yaml
id: nginx-shards

info:
  name: NGINX Shards Disclosure
  author: DhiyaneshDK
  severity: medium
  description: NGINX internal information, shards page exposed.
  reference:
    - https://infosecwriteups.com/how-i-got-rce-in-the-world-largest-russian-company-8e6e8288bc4e
  metadata:
    max-request: 2
    shodan-query: html:"Welcome to Nginx"
  tags: exposure,shards,nginx,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/static/shards.html"
      - "{{BaseURL}}/static/shards/html"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Logs"
          - "Database"
          - "online shards only"
        condition: and
        case-insensitive: true

      - type: status
        status:
          - 200
# digest: 490a0046304402202d74c9bfc761d5eeb8e9e70f9084d8bd7122bc984344d2467651ebcc8385487202205cb7f4be454f74286b8b69d5ba16435052176da3cbf78ec128879b7755ef858b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nginx-shards-nginx-shards-disclosure.yaml`](../../pocs/2025/2025_nginx-shards-nginx-shards-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/nginx-shards.yaml
- https://s4e.io/tools/nginx-shards-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.5.0
