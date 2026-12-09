---
title: 'makefile-exposure: Makefile - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Makefile
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/makefile-exposure.yaml
biupoc_url: https://poc.biu.life/ti/hWqwM09LVdWn0830wkyGqBNyk-nKC8ylIxhjeaaa7DVGoeTdlRSNqaFL2hrT2DptXl7s
references:
- https://pentest-tools.com/vulnerabilities-exploits/makefile-exposure_28469
- https://s4e.io/tools/makefile-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://cve.imfht.com/poc_detail/72211429bdced7dae163219addaf2785842e221c
---

# makefile-exposure: Makefile - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hWqwM09LVdWn0830wkyGqBNyk-nKC8ylIxhjeaaa7DVGoeTdlRSNqaFL2hrT2DptXl7s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Makefile
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detected Makefile configuration file was identified, which potentially exposed build process details, author information, and directory structure

## PoC

```yaml
id: makefile-exposure

info:
  name: Makefile - Exposure
  author: 0x_Akoko
  severity: low
  description: |
    Detected Makefile configuration file was identified, which potentially exposed build process details, author information, and directory structure
  reference:
    - https://www.gnu.org/software/make/manual/make.html
  metadata:
    verified: true
    max-request: 2
  tags: exposure,config,makefile,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/Makefile"
      - "{{BaseURL}}/makefile"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_any(body, "PHONY:", "all:", "clean:", ".SUFFIXES:", "$(MAKE)")'
          - '!contains_any(body,"<!DOCTYPE","<html","<script>")'
          - 'len(body) > 100 && len(body) < 100000'
        condition: and
# digest: 490a0046304402203bbd6b8be50ae71fca1103eed389c4a2817d0baded1343fb2fb7eb7494450224022014b4e815337101cd984f8745ec0261479382815c73760467b31c5b6ed0e8cd74:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_makefile-exposure-makefile-exposure.yaml`](../../pocs/2026/2026_makefile-exposure-makefile-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/makefile-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/makefile-exposure_28469
- https://s4e.io/tools/makefile-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://cve.imfht.com/poc_detail/72211429bdced7dae163219addaf2785842e221c
