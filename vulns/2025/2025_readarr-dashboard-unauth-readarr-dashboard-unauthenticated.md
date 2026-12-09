---
title: 'readarr-dashboard-unauth: Readarr Dashboard - Unauthenticated'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Readarr
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/readarr-dashboard-unauth.yaml
biupoc_url: https://poc.biu.life/ti/b3bRnXf3uFr-0J88JhMklgoNqJHLxjb0x88xoStXd_XBObHeAJQ3_YIM6cP7IO9pkR761Av4nKkZw3Z8XtsJ2Uxf9ySHrrY
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/readarr-dashboard-unauth.yaml
- https://s4e.io/tools/readarr-security-misconfiguration-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.4
---

# readarr-dashboard-unauth: Readarr Dashboard - Unauthenticated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b3bRnXf3uFr-0J88JhMklgoNqJHLxjb0x88xoStXd_XBObHeAJQ3_YIM6cP7IO9pkR761Av4nKkZw3Z8XtsJ2Uxf9ySHrrY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Readarr
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Exposure of Readarr dashboard which can lead to sensitive information disclosure.

## PoC

```yaml
id: readarr-dashboard-unauth

info:
  name: Readarr Dashboard - Unauthenticated
  author: ProjectDiscoveryAI
  severity: medium
  description: |
    Exposure of Readarr dashboard which can lead to sensitive information disclosure.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"readarr"
  tags: readarr,dashboard,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Readarr</title>"

      - type: word
        part: body
        words:
          - "Login - Readarr"
        negative: true

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d96c31174cc972af0371460af16a5a2008d32f8de5106520de68bf7a9f9325d50221009d8419dbe4aba3f7375f4a5e4d0327f81d19aeed50df415d2e1a52b7c649789d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_readarr-dashboard-unauth-readarr-dashboard-unauthenticated.yaml`](../../pocs/2025/2025_readarr-dashboard-unauth-readarr-dashboard-unauthenticated.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/readarr-dashboard-unauth.yaml
- https://s4e.io/tools/readarr-security-misconfiguration-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.4
