---
title: 'opencart-error-log: OpenCart Error Log Disclosure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: OpenCart
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/opencart-error-log.yaml
biupoc_url: https://poc.biu.life/ti/ZFOgTTgLtz9a_PckXeLcxVHRqTaimkKqWsAHGWyqHq26BbADW-K83p-Q6a5AEngsTfL2A44E1VfgfVcL_SXCbmZ1lXA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/opencart-error-log.yaml
- https://pentest-tools.com/vulnerabilities-exploits/opencart-error-log-disclosure_28590
- https://docs.opencart.com/admin-interface/system/maintenance/error-logs
- https://www.antropy.co.uk/blog/opencart-error-log-locations/
- https://support.opencartgreece.gr/en/how-to-logs/
- https://github.com/projectdiscovery/nuclei-templates
---

# opencart-error-log: OpenCart Error Log Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZFOgTTgLtz9a_PckXeLcxVHRqTaimkKqWsAHGWyqHq26BbADW-K83p-Q6a5AEngsTfL2A44E1VfgfVcL_SXCbmZ1lXA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：OpenCart
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Detected exposed OpenCart error log files that may contain sensitive informationincluding file paths, database errors, PHP warnings, and internal application details.

## PoC

```yaml
id: opencart-error-log

info:
  name: OpenCart Error Log Disclosure
  author: DhiyaneshDk
  severity: medium
  description: |
    Detected exposed OpenCart error log files that may contain sensitive information
    including file paths, database errors, PHP warnings, and internal application details.
  reference:
    - https://www.opencart.com/
    - https://docs.opencart.com/en-gb/administration/
  metadata:
    verified: true
    max-request: 5
  tags: opencart,exposure,logs,disclosure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/system/storage/logs/error.log"
      - "{{BaseURL}}/opencart/system/storage/logs/error.log"
      - "{{BaseURL}}/storage/logs/error.log"
      - "{{BaseURL}}/error.log"
      - "{{BaseURL}}/system/logs/error.log"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "PHP Notice"
          - "PHP Warning"
          - "PHP Error"
          - "PHP Fatal error"
          - "opencart"
          - "catalog/controller"
          - "catalog/model"
          - "system/library"
          - "Undefined index"
          - "MySQL"
          - "mysqli"
        condition: or

      - type: regex
        part: body
        regex:
          - "\\d{4}-\\d{2}-\\d{2}\\s+\\d{2}:\\d{2}:\\d{2}"
          - "\\[error\\]|\\[warning\\]|\\[notice\\]"
        condition: or

      - type: status
        status:
          - 200
# digest: 490a0046304402206d001700f4a3fd7dd7ad7b6d597daf18a7dbe72b9a89b42bd50bd6cc1b3ff479022024a1efeb30f44e211d07525b771bfeb6256c45af14b69c0078f924cf22253913:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_opencart-error-log-opencart-error-log-disclosure.yaml`](../../pocs/2026/2026_opencart-error-log-opencart-error-log-disclosure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/opencart-error-log.yaml
- https://pentest-tools.com/vulnerabilities-exploits/opencart-error-log-disclosure_28590
- https://docs.opencart.com/admin-interface/system/maintenance/error-logs
- https://www.antropy.co.uk/blog/opencart-error-log-locations/
- https://support.opencartgreece.gr/en/how-to-logs/
- https://github.com/projectdiscovery/nuclei-templates
