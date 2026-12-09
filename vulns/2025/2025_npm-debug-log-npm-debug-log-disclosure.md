---
title: 'npm-debug-log: NPM Debug Log Disclosure'
cve: ''
severity: 低危
type: ''
vendor: npmjs
product: npm debug log
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/npm-debug-log.yaml
biupoc_url: https://poc.biu.life/ti/VDtQormwo_XaT6YrT1lPdzZCutGCROg0zVXh6tfyYotlvRpsPVooxlGb4GgcrdrXH7ZSi4Waa_SMCDDt
references:
- https://www.acunetix.com/vulnerabilities/web/npm-log-file-publicly-accessible-npm-debug-log/
- https://www.tenable.com/plugins/was/114780
- https://docs.npmjs.com/generating-and-locating-npm-debug.log-files/
- https://4thoughtmarketing.com/wp-content/uploads/2023/07/Detectify_Coverage_July_2018.pdf
---

# npm-debug-log: NPM Debug Log Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VDtQormwo_XaT6YrT1lPdzZCutGCROg0zVXh6tfyYotlvRpsPVooxlGb4GgcrdrXH7ZSi4Waa_SMCDDt) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：npm debug log
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

NPM Debug log file exposed.

## PoC

```yaml
id: npm-debug-log

info:
  name: NPM Debug Log Disclosure
  author: Hardik-Solanki
  severity: low
  description: NPM Debug log file exposed.
  reference:
    - https://github.com/maurosoria/dirsearch/blob/master/db/dicc.txt
    - https://docs.npmjs.com/generating-and-locating-npm-debug.log-files
  classification:
    cpe: cpe:2.3:a:npmjs:npm:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: npmjs
    product: npm
    github-query: filename:npm-debug.log
  tags: exposure,npm,logs,debug,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/npm-debug.log"
      - "{{BaseURL}}/assets/npm-debug.log"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'verbose cli'
          - 'verbose stack'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502207e6686c4e3c5bd891749eb7f1d6747fa5f71bb7df6382c7b33a75c5cea67afab0221008c02c4dec9c7bce699ffe3642487cba04354883fb38836f97f857d85a42c8e2d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_npm-debug-log-npm-debug-log-disclosure.yaml`](../../pocs/2025/2025_npm-debug-log-npm-debug-log-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/npm-debug-log.yaml
- https://www.acunetix.com/vulnerabilities/web/npm-log-file-publicly-accessible-npm-debug-log/
- https://www.tenable.com/plugins/was/114780
- https://docs.npmjs.com/generating-and-locating-npm-debug.log-files/
- https://4thoughtmarketing.com/wp-content/uploads/2023/07/Detectify_Coverage_July_2018.pdf
