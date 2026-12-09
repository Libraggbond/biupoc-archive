---
title: 'oneinstack-control-center: OneinStack Control Center Dashboard - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: oneinStack Control Center
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/oneinstack-control-center.yaml
biupoc_url: https://poc.biu.life/ti/cB7K741KwxCQjQ0SWS9v_sFKpgB8LJPE-YIveP_J-pRlBOKe4PGycZ33-z3IdjHqXiL7QSfERGKvOyC6OS2Tt9ROldfHKWirkEqi1DldEFXrss4
references:
- https://s4e.io/tools/oneinstack-control-center-dashboard-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/pull/4241
- https://github.com/oneinstack/oneinstack
- https://oneinstack.com/
- https://oneinstack.com/en/docs/
- https://www.how2shout.com/how-to/oneinstack-how-to-install-it-on-ubuntu-and-centos.html
---

# oneinstack-control-center: OneinStack Control Center Dashboard - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cB7K741KwxCQjQ0SWS9v_sFKpgB8LJPE-YIveP_J-pRlBOKe4PGycZ33-z3IdjHqXiL7QSfERGKvOyC6OS2Tt9ROldfHKWirkEqi1DldEFXrss4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：oneinStack Control Center
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

OneinStack Control Center dashboard was detected.

## PoC

```yaml
id: oneinstack-control-center

info:
  name: OneinStack Control Center Dashboard - Detect
  author: theabhinavgaur
  severity: medium
  description: |
    OneinStack Control Center dashboard was detected.
  reference:
    - https://github.com/oneinstack/oneinstack
    - https://oneinstack.com/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"OneinStack"
  tags: misconfig,exposure,panel,oneinstack,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(body, "OneinStack")'
          - 'contains_any(body, "Control center", "控制中心" , "id=\"backup_link")'
        condition: and
# digest: 4a0a004730450221008d0d37b7a7054b4899520d81e9260f4981c05bcb956ca0200452a9acb0199447022067d0ecf0fc1b69b167bad3b67148dc0e5c1579418ac05e519815e93ff8f58127:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_oneinstack-control-center-oneinstack-control-center-dashboard-detect.yaml`](../../pocs/2025/2025_oneinstack-control-center-oneinstack-control-center-dashboard-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/oneinstack-control-center.yaml
- https://s4e.io/tools/oneinstack-control-center-dashboard-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/pull/4241
- https://github.com/oneinstack/oneinstack
- https://oneinstack.com/
- https://oneinstack.com/en/docs/
- https://www.how2shout.com/how-to/oneinstack-how-to-install-it-on-ubuntu-and-centos.html
