---
title: 'jfa-go-installer: jfa-go Setup Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: jfa go installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/jfa-go-installer.yaml
biupoc_url: https://poc.biu.life/ti/_URLBJZy8wd8bVAiPBV9VSAyF2L_G-JQIHeAqFtcoEx_pHMTAD45kR4IYDlyHCWJgRoHMIYH7pHtfyYnvb1rtf5qfA
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/jfa-go-installer.yaml
---

# jfa-go-installer: jfa-go Setup Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_URLBJZy8wd8bVAiPBV9VSAyF2L_G-JQIHeAqFtcoEx_pHMTAD45kR4IYDlyHCWJgRoHMIYH7pHtfyYnvb1rtf5qfA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：jfa go installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed jfa-go Setup page.

## PoC

```yaml
id: jfa-go-installer

info:
  name: jfa-go Setup Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed jfa-go Setup page.
  reference:
    - https://github.com/hrfee/jfa-go
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Setup - jfa-go"
  tags: misconfig,install,exposure,jfa-go,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Setup - jfa-go"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100eeff1d3225a38f9674e8adac034765f10b51122a16c53081c99f41c5f1ea9c1d02203f320b9854e76c4d7d751228340824a6fda611b2a096e787882d4c44b790cf9e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jfa-go-installer-jfa-go-setup-page-exposure.yaml`](../../pocs/2025/2025_jfa-go-installer-jfa-go-setup-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/jfa-go-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/jfa-go-installer.yaml
