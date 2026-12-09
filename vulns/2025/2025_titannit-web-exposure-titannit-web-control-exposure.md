---
title: 'titannit-web-exposure: TitanNit Web Control - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: TitanNit Web Control
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/titannit-web-exposure.yaml
biupoc_url: https://poc.biu.life/ti/PmxREZxKIrdEoJ-sGIdRPIpi1QcMEiRUTtKKwvwYWxcRM3VJ5WNcNtPGQiQLvXAHt5FrrkmxUeqaZKcHyj0i-3V3OoCvg0I
references:
- https://www.exploit-db.com/exploits/51853
- https://s4e.io/tools/titannit-web-control-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2024/CVE-2024-9166.yaml
- https://www.zeroscience.mk/old2/en/vulnerabilities/ZSL-2023-5801.php
- https://forum.ksec.co.uk/t/remote-titannit-web-control-2-01-atemio-7600-root-remote-code-execution/2580
- https://www.securityhome.eu/os//exploit.php?eid=20272569636564e77cbfe751.29629872
---

# titannit-web-exposure: TitanNit Web Control - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PmxREZxKIrdEoJ-sGIdRPIpi1QcMEiRUTtKKwvwYWxcRM3VJ5WNcNtPGQiQLvXAHt5FrrkmxUeqaZKcHyj0i-3V3OoCvg0I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：TitanNit Web Control
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: titannit-web-exposure

info:
  name: TitanNit Web Control - Exposure
  author: DhiyaneshDk
  severity: medium
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"TitanNit Web Control"
  tags: misconfig,titannit,webcontrol,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>TitanNit Web Control"
          - "System</a>"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022011e6e20f5ce39ba3540e16bb8e18ec89d2263fc447ba7a28361633e0c5a98f3d022100ab7f7e6305d5cde03798a876f615d460af024422023bf9b35a06baf52724bee7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_titannit-web-exposure-titannit-web-control-exposure.yaml`](../../pocs/2025/2025_titannit-web-exposure-titannit-web-control-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/titannit-web-exposure.yaml
- https://www.exploit-db.com/exploits/51853
- https://s4e.io/tools/titannit-web-control-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2024/CVE-2024-9166.yaml
- https://www.zeroscience.mk/old2/en/vulnerabilities/ZSL-2023-5801.php
- https://forum.ksec.co.uk/t/remote-titannit-web-control-2-01-atemio-7600-root-remote-code-execution/2580
- https://www.securityhome.eu/os//exploit.php?eid=20272569636564e77cbfe751.29629872
