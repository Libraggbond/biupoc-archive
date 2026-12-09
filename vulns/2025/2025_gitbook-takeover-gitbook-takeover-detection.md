---
title: 'gitbook-takeover: gitbook takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gitbook
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/gitbook-takeover.yaml
biupoc_url: https://poc.biu.life/ti/ARWoLSZ0k5r1k31fGI-3MB1wqhaI_otXAKrTmo4v5734B37HA9mQtaNpsVKwI9gDZAJOqiXf8UI-
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/gitbook-takeover.yaml
- https://s4e.io/tools/gitbook-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/259
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://hackerone.com/reports/223625
- https://github.com/projectdiscovery/nuclei-templates
- https://angelica.gitbook.io/hacktricks/pentesting-web/domain-subdomain-takeover
---

# gitbook-takeover: gitbook takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ARWoLSZ0k5r1k31fGI-3MB1wqhaI_otXAKrTmo4v5734B37HA9mQtaNpsVKwI9gDZAJOqiXf8UI-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gitbook
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

gitbook takeover was detected.

## PoC

```yaml
id: gitbook-takeover

info:
  name: gitbook takeover detection
  author: philippedelteil
  severity: high
  description: gitbook takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/259
    - https://hackerone.com/reports/223625
  metadata:
    max-request: 1
  tags: takeover,gitbook,hackerone,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - Host != ip

      - type: word
        words:
          - "If you need specifics, here's the error"
          - "Domain not found"
        condition: and

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4b0a0048304602210084838671cee48322669b8fe86b646a47d1766287bfa16e06d5a821e79a29826b022100f9f754f6067413622a94aca5fb28608e89bb628ccec78f6ad871bfb3e813382b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gitbook-takeover-gitbook-takeover-detection.yaml`](../../pocs/2025/2025_gitbook-takeover-gitbook-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/gitbook-takeover.yaml
- https://s4e.io/tools/gitbook-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/259
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://hackerone.com/reports/223625
- https://github.com/projectdiscovery/nuclei-templates
- https://angelica.gitbook.io/hacktricks/pentesting-web/domain-subdomain-takeover
