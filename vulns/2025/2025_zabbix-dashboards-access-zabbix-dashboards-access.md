---
title: 'zabbix-dashboards-access: zabbix-dashboards-access'
cve: ''
severity: 中危
type: ''
vendor: zabbix
product: zabbix dashboards access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/zabbix-dashboards-access.yaml
biupoc_url: https://poc.biu.life/ti/bPpoO0IcqaL2eH6oiXYZlVoCzM4M33T-vHRwcIH2OaDUXFBOO-d_6UpUssCFBmkN6d047bU
references:
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/afrog/
- https://www.zabbix.com/documentation/8.0/en/manual/web_interface/frontend_sections/dashboards
- https://www.reddit.com/r/zabbix/comments/1gu1d57/zabbix_dashboard_access/
- https://www.zabbix.com/forum/zabbix-help/487908-dashboard-access
- https://github.com/derkalle4/zabbix-dashboard
- https://github.com/grafana/grafana-zabbix
- https://github.com/galindro/zabbix-dashing
- https://www.zabbix.com/forum/zabbix-help/486909-zabbix-dashboards-availability-over-internet
- https://serverspace.io/support/help/creating-and-customizing-dashboards-in-zabbix/
---

# zabbix-dashboards-access: zabbix-dashboards-access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bPpoO0IcqaL2eH6oiXYZlVoCzM4M33T-vHRwcIH2OaDUXFBOO-d_6UpUssCFBmkN6d047bU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：zabbix dashboards access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

zabbix-dashboards-access guest login credentials were successful.

## PoC

```yaml
id: zabbix-dashboards-access

info:
  name: zabbix-dashboards-access
  author: pussycat0x,vsh00t
  severity: medium
  description: zabbix-dashboards-access guest login credentials were successful.
  reference:
    - https://www.exploit-db.com/ghdb/5595
    - https://packetstormsecurity.com/files/163657/zabbix5x-sqlxss.txt
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:C/C:L/I:N/A:N
    cvss-score: 5.8
    cwe-id: CWE-522
  metadata:
    max-request: 1
  tags: edb,packetstorm,zabbix,unauth,misconfig,xss,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/zabbix/zabbix.php?action=dashboard.list"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Create dashboard"
          - "Zabbix SIA"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502205e9de5cfd7e8497b2a52f50b980e8652d82f17592894a84b060974facabd59f8022100e6106d29c2b1534a53ff3967c087d3fbcdd6664f49210dde2f6c91ef10539a5a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_zabbix-dashboards-access-zabbix-dashboards-access.yaml`](../../pocs/2025/2025_zabbix-dashboards-access-zabbix-dashboards-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/zabbix-dashboards-access.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/afrog/
- https://www.zabbix.com/documentation/8.0/en/manual/web_interface/frontend_sections/dashboards
- https://www.reddit.com/r/zabbix/comments/1gu1d57/zabbix_dashboard_access/
- https://www.zabbix.com/forum/zabbix-help/487908-dashboard-access
- https://github.com/derkalle4/zabbix-dashboard
- https://github.com/grafana/grafana-zabbix
- https://github.com/galindro/zabbix-dashing
- https://www.zabbix.com/forum/zabbix-help/486909-zabbix-dashboards-availability-over-internet
- https://serverspace.io/support/help/creating-and-customizing-dashboards-in-zabbix/
