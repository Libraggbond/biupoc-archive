---
title: 'knowledgetree-installer: KnowledgeTree Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: knowledgetree
product: KnowledgeTree Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/knowledgetree-installer.yaml
biupoc_url: https://poc.biu.life/ti/BCX9ClkAFwZDQqhiKUO2ixua8wWUoY6qrHgzhMr_xJcLvaJ6M1UoRN4OeXrlfyWFCTJYjdHWy0SM5HoP7sFs20ESuw
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.7.2
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/knowledgetree-installer.yaml
---

# knowledgetree-installer: KnowledgeTree Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BCX9ClkAFwZDQqhiKUO2ixua8wWUoY6qrHgzhMr_xJcLvaJ6M1UoRN4OeXrlfyWFCTJYjdHWy0SM5HoP7sFs20ESuw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：KnowledgeTree Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

KnowledgeTree is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: knowledgetree-installer

info:
  name: KnowledgeTree Installer Exposure
  author: ritikchaddha
  severity: high
  description: KnowledgeTree is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:knowledgetree:knowledgetree:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: knowledgetree
    product: knowledgetree
    shodan-query: title:"KnowledgeTree Installer"
  tags: misconfig,knowledgetree,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/setup/wizard/'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>KnowledgeTree Installer'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100c1198a92eaf68d1b4bb589536d8323ae27e6a902391219ebc4ae09bc530213fe022100827dcc6230ecf51487837f2199cec0dacb6dab7c1ddc351339fae78a0857d803:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_knowledgetree-installer-knowledgetree-installer-exposure.yaml`](../../pocs/2025/2025_knowledgetree-installer-knowledgetree-installer-exposure.yaml)


## 参考链接

- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.7.2
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/knowledgetree-installer.yaml
