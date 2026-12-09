---
title: 'xampp-environment-variables: XAMPP Environment Variables Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: xampp
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/xampp-environment-variables.yaml
biupoc_url: https://poc.biu.life/ti/0hClsKkkA0io0qGrJoIHMUq9x5YCKpFcdi49KK4fN95gAhLgdX1atubTU_jrpoRu-337nAgh4ymwIljJCdRomMeF2eShK2B9wQg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/xampp-environment-variables.yaml
- https://s4e.io/tools/xampp-environment-variables-exposure-scanner
- https://robsnotebook.com/xampp-cgi-bin-cleaning/
---

# xampp-environment-variables: XAMPP Environment Variables Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0hClsKkkA0io0qGrJoIHMUq9x5YCKpFcdi49KK4fN95gAhLgdX1atubTU_jrpoRu-337nAgh4ymwIljJCdRomMeF2eShK2B9wQg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：xampp
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

printenv.pl file is exposed in XAMPP leaking environment variables.

## PoC

```yaml
id: xampp-environment-variables

info:
  name: XAMPP Environment Variables Exposure
  author: melbadry9,DhiyaneshDK
  severity: low
  description: printenv.pl file is exposed in XAMPP leaking environment variables.
  metadata:
    max-request: 1
  tags: exposure,xampp,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/cgi-bin/printenv.pl"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<TITLE>Environment Variables</TITLE>"
          - "Environment Variables:"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100dcdea261b43744ac455045e2d98525876e2d1e8073aa2aa749413a50a11899130220277e78b547e9b3e7e04ec7acd22c8520db520d45ecbc3e4c7d4f9319e26be7f3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_xampp-environment-variables-xampp-environment-variables-exposure.yaml`](../../pocs/2025/2025_xampp-environment-variables-xampp-environment-variables-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/xampp-environment-variables.yaml
- https://s4e.io/tools/xampp-environment-variables-exposure-scanner
- https://robsnotebook.com/xampp-cgi-bin-cleaning/
