---
title: 'unauthenticated-lansweeper: Unauthenticated Lansweeper Instance'
cve: ''
severity: 高危
type: ''
vendor: ''
product: unauthenticated lansweeper
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-lansweeper.yaml
biupoc_url: https://poc.biu.life/ti/TLAabbtp7iPVeiEqzqyI8u5WjaqWZLOLlQuqEBxFUc3s61CO2QOMYIbw9WL11nLGXk3ASy_vnMZNcgDtJQmwbLWK3KQ
references:
- https://github.com/ping-0day/templates/blob/main/unauthenticated-lansweeper.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/unauthenticated-lansweeper.yaml
- https://github.com/securitytest3r/nuclei_templates_work/blob/main/unauthenticated-lansweeper.yaml
- https://github.com/NightRang3r/misc_nuclei_templates/blob/main/unauthenticated-lansweeper.yaml
- https://www.nccgroup.com/research/technical-advisory-unauthenticated-sql-injection-in-lansweeper/
- https://www.exploit-db.com/exploits/48618
---

# unauthenticated-lansweeper: Unauthenticated Lansweeper Instance

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TLAabbtp7iPVeiEqzqyI8u5WjaqWZLOLlQuqEBxFUc3s61CO2QOMYIbw9WL11nLGXk3ASy_vnMZNcgDtJQmwbLWK3KQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：unauthenticated lansweeper
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Lansweeper Instance is exposed.

## PoC

```yaml
id: unauthenticated-lansweeper

info:
  name: Unauthenticated Lansweeper Instance
  author: divya_mudgal
  severity: high
  description: Lansweeper Instance is exposed.
  metadata:
    max-request: 1
  tags: lansweeper,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/Default.aspx"

    matchers:
      - type: word
        words:
          - "Main page - Lansweeper"
# digest: 4b0a004830460221008a14feac4d6bb078848a3ef45f034b9512aee5fb9c4d87d134bf2d2c2556004002210091b0f288825788970e532a48b8c41d167c5068e47eb4952f40a94d235e7ccb50:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauthenticated-lansweeper-unauthenticated-lansweeper-instance.yaml`](../../pocs/2025/2025_unauthenticated-lansweeper-unauthenticated-lansweeper-instance.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-lansweeper.yaml
- https://github.com/ping-0day/templates/blob/main/unauthenticated-lansweeper.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/unauthenticated-lansweeper.yaml
- https://github.com/securitytest3r/nuclei_templates_work/blob/main/unauthenticated-lansweeper.yaml
- https://github.com/NightRang3r/misc_nuclei_templates/blob/main/unauthenticated-lansweeper.yaml
- https://www.nccgroup.com/research/technical-advisory-unauthenticated-sql-injection-in-lansweeper/
- https://www.exploit-db.com/exploits/48618
