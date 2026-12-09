---
title: 'smarterstats-setup: SmarterStats Setup Exposure'
cve: ''
severity: 高危
type: ''
vendor: smartertools
product: smarterstats setup
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/smarterstats-setup.yaml
biupoc_url: https://poc.biu.life/ti/rDri1X-6A6QB0BQb-3M3MTxK5WLF5EMD3nuRC9vv3HiguVBh8Mb0IPXj_nExNnAFPtmqmG3AHW_vFU0yRpM
references:
- https://s4e.io/tools/smarterstats-setup-file-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/smarterstats-setup.yaml
- https://help.smartertools.com/smarterstats/current/topics/installation/installation
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.7
- https://help.smartertools.com/smarterstats/current/topics/gettingstarted
---

# smarterstats-setup: SmarterStats Setup Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rDri1X-6A6QB0BQb-3M3MTxK5WLF5EMD3nuRC9vv3HiguVBh8Mb0IPXj_nExNnAFPtmqmG3AHW_vFU0yRpM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：smarterstats setup
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SmarterStats Setup is exposed.

## PoC

```yaml
id: smarterstats-setup

info:
  name: SmarterStats Setup Exposure
  author: tess
  severity: high
  description: SmarterStats Setup is exposed.
  classification:
    cpe: cpe:2.3:a:smartertools:smarterstats:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: smartertools
    product: smarterstats
    shodan-query: title:"Welcome to SmarterStats!"
  tags: misconfig,smarterstats,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/Admin/frmWelcome.aspx'

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "SmarterStats - SmarterStats"
          - "Create System Administrator"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100b5cfed39f5e24e7d0c98bdbf4ebfee9349eb251bf9277e80bd6eea713407222a022100bd7675572f4ef29097319be7d1d6d7b319f6bdc8ed70f9527ea22f4b2473bc41:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_smarterstats-setup-smarterstats-setup-exposure.yaml`](../../pocs/2025/2025_smarterstats-setup-smarterstats-setup-exposure.yaml)


## 参考链接

- https://s4e.io/tools/smarterstats-setup-file-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/smarterstats-setup.yaml
- https://help.smartertools.com/smarterstats/current/topics/installation/installation
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.7
- https://help.smartertools.com/smarterstats/current/topics/gettingstarted
