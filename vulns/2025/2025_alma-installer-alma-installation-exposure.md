---
title: 'alma-installer: Alma Installation Exposure'
cve: ''
severity: 高危
type: ''
vendor: almapay
product: alma installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/alma-installer.yaml
biupoc_url: https://poc.biu.life/ti/X_vOCESpviqz2Zt5145hHHESqJLq6jm5h-CzzLye-KBqGFxjG10OPQmDjHB4f-nb0IUqLKQ6x3k_01am
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/alma-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.5
- https://www.scribd.com/document/750003702/nykaa
---

# alma-installer: Alma Installation Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X_vOCESpviqz2Zt5145hHHESqJLq6jm5h-CzzLye-KBqGFxjG10OPQmDjHB4f-nb0IUqLKQ6x3k_01am) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：alma installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Alma is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: alma-installer

info:
  name: Alma Installation Exposure
  author: DhiyaneshDK
  severity: high
  description: Alma is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:almapay:alma:*:*:*:*:wordpress:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: almapay
    product: alma
    shodan-query: title:"Alma Installation"
  tags: misconfig,alma,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/setup/start'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Setup wizard | Alma Installation</title>'

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502205d755ef14ee4ac720b96a67192cafb0c740d86c4c6ee84a2fb8770a1bc4cc521022100a28fcf95460bf2ccf54b15c1730dc418a78ecb37cb9b29801fcd0cbc51a65382:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_alma-installer-alma-installation-exposure.yaml`](../../pocs/2025/2025_alma-installer-alma-installation-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/alma-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.5
- https://www.scribd.com/document/750003702/nykaa
