---
title: 'dd-wrt-controlpanel-exposure: DD-WRT Control Panel - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: dd-wrt-controlpanel-exposure
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/dd-wrt-controlpanel-exposure.yaml
biupoc_url: https://poc.biu.life/ti/EQ9SCH260-QxPaNE_YauaSV5HJRJBL1abYbU8uDyWtPzlbLipB67Pp5Oa6XYdi1hvqoDii0VrFyweQs1z5qc7Z3arhrMNi5CTA
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://s4e.io/tools/dd-wrt-control-panel-exposure-scanner
- https://forum.dd-wrt.com/forum/viewtopic.php?p=1219027
- https://wiki.dd-wrt.com/wiki/index.php/Web_interface
---

# dd-wrt-controlpanel-exposure: DD-WRT Control Panel - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EQ9SCH260-QxPaNE_YauaSV5HJRJBL1abYbU8uDyWtPzlbLipB67Pp5Oa6XYdi1hvqoDii0VrFyweQs1z5qc7Z3arhrMNi5CTA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：dd-wrt-controlpanel-exposure
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The DD-WRT web interface was found exposed without proper access controls, potentially allowing unauthorized users to view.

## PoC

```yaml
id: dd-wrt-controlpanel-exposure

info:
  name: DD-WRT Control Panel - Exposure
  author: DhiyaneshDk
  severity: low
  description: |
    The DD-WRT web interface was found exposed without proper access controls, potentially allowing unauthorized users to view.
  reference:
    - https://wiki.dd-wrt.com/wiki/index.php/Web_interface
    - https://dd-wrt.com/
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.favicon.hash:252728887
  tags: dd-wrt,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: dsl
        dsl:
          - "contains_all(body, 'DD-WRT Control Panel','WAN IPv6')"
          - "status_code == 200"
        condition: and
# digest: 490a0046304402207df5cde23a21f4ee2d4811b39e9ecc9e6380c71bdb95106ac7df8a36d59cf589022043495e1fb6591ccb841f7a2468a36bf61ff5e10c28ebaa95a1b3a3f1fee4e988:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dd-wrt-controlpanel-exposure-dd-wrt-control-panel-exposure.yaml`](../../pocs/2025/2025_dd-wrt-controlpanel-exposure-dd-wrt-control-panel-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/dd-wrt-controlpanel-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://s4e.io/tools/dd-wrt-control-panel-exposure-scanner
- https://forum.dd-wrt.com/forum/viewtopic.php?p=1219027
- https://wiki.dd-wrt.com/wiki/index.php/Web_interface
