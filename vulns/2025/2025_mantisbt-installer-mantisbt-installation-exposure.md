---
title: 'mantisbt-installer: MantisBT Installation Exposure'
cve: ''
severity: 高危
type: ''
vendor: mantisbt
product: MantisBT
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mantisbt-installer.yaml
biupoc_url: https://poc.biu.life/ti/NymPc4YW3MK85tvsH6HKBmC2oVgyujGGkrx4FccwXoHPFTsxZhzqIIGZgU49xOAwDjbcXreoj-0pU9cvywhJHnMe
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mantisbt-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.5
- https://changes.detectify.com/en/new-http-tests
- https://forums.azcwr.org/post.php?p=PU7jscNBaS
- https://vulners.com/openvas/OPENVAS:1361412562310107307
---

# mantisbt-installer: MantisBT Installation Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NymPc4YW3MK85tvsH6HKBmC2oVgyujGGkrx4FccwXoHPFTsxZhzqIIGZgU49xOAwDjbcXreoj-0pU9cvywhJHnMe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：MantisBT
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

MantisBT is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: mantisbt-installer

info:
  name: MantisBT Installation Exposure
  author: DhiyaneshDK
  severity: high
  description: MantisBT is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:mantisbt:mantisbt:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: mantisbt
    product: mantisbt
    shodan-query: html:"Administration - Installation - MantisBT"
  tags: misconfig,mantisbt,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/admin/install.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Administration - Installation - MantisBT"

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100c2e2777584ee6664e491df9652c7f00ee54e258b323420c8eb7761cf6bfb43270220629eed57ff43141698f2345b20e8e928d3c1e4c9df8328a28328208d252564f0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mantisbt-installer-mantisbt-installation-exposure.yaml`](../../pocs/2025/2025_mantisbt-installer-mantisbt-installation-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mantisbt-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.5
- https://changes.detectify.com/en/new-http-tests
- https://forums.azcwr.org/post.php?p=PU7jscNBaS
- https://vulners.com/openvas/OPENVAS:1361412562310107307
