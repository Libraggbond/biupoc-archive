---
title: 'moodle-installer: Moodle Installation Exposure'
cve: ''
severity: 高危
type: ''
vendor: moodle
product: moodle installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/moodle-installer.yaml
biupoc_url: https://poc.biu.life/ti/9E1NLEiI7NmU8L1rwd-n6yOwhwCntnn53zLSIxPsRorBrGFzScwLc1DH-aF5GizLw34rSLP6WR8G90QpdEM
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/moodle-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
---

# moodle-installer: Moodle Installation Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9E1NLEiI7NmU8L1rwd-n6yOwhwCntnn53zLSIxPsRorBrGFzScwLc1DH-aF5GizLw34rSLP6WR8G90QpdEM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：moodle installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Moodle is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: moodle-installer

info:
  name: Moodle Installation Exposure
  author: tess
  severity: high
  description: Moodle is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:moodle:moodle:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: moodle
    product: moodle
    shodan-query: title:"Installation Moodle"
  tags: misconfig,moodle,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Installation - Moodle"

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022026a22b1b2f80aaef3bfcf6f02b59dbdbf8cd6913f552e7afe22159b915d232ba022100f2c4d591833f9a5cddd731b90ae3d283754d2bdef56fbe530bc497dc516515f8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_moodle-installer-moodle-installation-exposure.yaml`](../../pocs/2025/2025_moodle-installer-moodle-installation-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/moodle-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
