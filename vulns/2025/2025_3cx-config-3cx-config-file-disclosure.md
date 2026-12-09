---
title: '3cx-config: 3CX Config - File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: 3CX Config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/3cx-config.yaml
biupoc_url: https://poc.biu.life/ti/wYuXwtcW64Ugy-iEN0_IaCcEIKReujDomr4IB4-tu15oAMiahrqZgebO4m4trsVOHLd_Z1RmnRJ1d0G6
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/3cx-config.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/exposures/configs
- https://github.com/projectdiscovery/nuclei-templates
---

# 3cx-config: 3CX Config - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wYuXwtcW64Ugy-iEN0_IaCcEIKReujDomr4IB4-tu15oAMiahrqZgebO4m4trsVOHLd_Z1RmnRJ1d0G6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：3CX Config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

3CX Configuration file was discovered.

## PoC

```yaml
id: 3cx-config

info:
  name: 3CX Config - File Disclosure
  author: DhiyaneshDk
  severity: low
  description: |
    3CX Configuration file was discovered.
  reference:
    - https://www.3cx.com/docs/configure-pbx-automatically/
  classification:
    cwe-id: CWE-219,CWE-552
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"setupconfig.xml"
  tags: 3cx,config,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/SetupConfig.xml"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "3CX"
          - "<SetupConfig"
        condition: and

      - type: word
        part: content_type
        words:
          - "application/xml"
# digest: 4a0a004730450220341121cc6ffbcd3941d6035c31a4cb179efdc81a05a7d5ed6f6ca548d1b5173c022100f732f4290229766bcdf5dc64ec2ae72f8e6670400b6b31420785a9d390248d7d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_3cx-config-3cx-config-file-disclosure.yaml`](../../pocs/2025/2025_3cx-config-3cx-config-file-disclosure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/3cx-config.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/exposures/configs
- https://github.com/projectdiscovery/nuclei-templates
