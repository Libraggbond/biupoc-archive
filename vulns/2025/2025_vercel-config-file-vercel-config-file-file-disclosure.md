---
title: 'vercel-config-file: Vercel Config File - File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Vercel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/vercel-config-file.yaml
biupoc_url: https://poc.biu.life/ti/CDEp2YVMiALMaz-8HTK1AO_ZM3rvRFIz_AjrcnEpCkvkfp0wYruA8jJxF7kwh_4bGhuMZ_seU7zb4aXBCtGE4d1VnAQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/vercel-source-exposure.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://github.com/projectdiscovery/nuclei-templates
---

# vercel-config-file: Vercel Config File - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CDEp2YVMiALMaz-8HTK1AO_ZM3rvRFIz_AjrcnEpCkvkfp0wYruA8jJxF7kwh_4bGhuMZ_seU7zb4aXBCtGE4d1VnAQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Vercel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Vercel Config file is exposed.

## PoC

```yaml
id: vercel-config-file

info:
  name: Vercel Config File - File Disclosure
  author: DhiyaneshDk
  severity: low
  description: |
    Vercel Config file is exposed.
  reference:
    - https://vercel.com/docs/project-configuration
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"vercel.json"
  tags: exposure,files,vercel,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/vercel.json'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"builds": ['
          - '"routes": ['
          - '"use": "@vercel'
        condition: and
        case-insensitive: true

      - type: word
        part: content_type
        words:
          - 'application/json'
# digest: 4a0a00473045022100cc20b118d76edf90206a4ad572895f15af43cc72a5f03056411cdcbd85fcdeb102206448b3d93ea06a1b0e4f1829609aabd42aae1aea79f3b1070c37321267c2013b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_vercel-config-file-vercel-config-file-file-disclosure.yaml`](../../pocs/2025/2025_vercel-config-file-vercel-config-file-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/vercel-config-file.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/vercel-source-exposure.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://github.com/projectdiscovery/nuclei-templates
