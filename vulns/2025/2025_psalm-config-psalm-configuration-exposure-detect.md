---
title: 'psalm-config: Psalm Configuration Exposure - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: psalm-config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/psalm-config.yaml
biupoc_url: https://poc.biu.life/ti/_OtejygzA27E6R_6zns876ngfnlOhwyZuOyNT1tAbn9-osHHogj7fn4wlTLg3RE7yB-lo6xuvlgvXbyCUr4x_uDMfnp-
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/psalm-config.yaml
- https://s4e.io/tools/psalm-config-exposure-detection-scanner
- https://psalm.dev/docs/running_psalm/configuration/
---

# psalm-config: Psalm Configuration Exposure - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_OtejygzA27E6R_6zns876ngfnlOhwyZuOyNT1tAbn9-osHHogj7fn4wlTLg3RE7yB-lo6xuvlgvXbyCUr4x_uDMfnp-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：psalm-config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Psalm configuration page was detected.

## PoC

```yaml
id: psalm-config

info:
  name: Psalm Configuration Exposure - Detect
  author: DhiyaneshDK
  severity: low
  description: |
    Psalm configuration page was detected.
  reference:
    - https://psalm.dev/docs/running_psalm/configuration/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:N
    cvss-score: 0
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"psalm.xml"
  tags: devops,exposure,php,psalm,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/psalm.xml"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<psalm'
          - '<projectFiles'
          - 'xmlns:xsi'
        condition: and

      - type: word
        part: header
        words:
          - "application/xml"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502204c967c54025a4d7653dd1a4d9759fb9a2fbe2f000744f353e03a6d06e7c1fde6022100e36c13aaa63ea1f51323f19ec5747c4cefbe3678092eeff9dc424840fb58d290:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_psalm-config-psalm-configuration-exposure-detect.yaml`](../../pocs/2025/2025_psalm-config-psalm-configuration-exposure-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/psalm-config.yaml
- https://s4e.io/tools/psalm-config-exposure-detection-scanner
- https://psalm.dev/docs/running_psalm/configuration/
