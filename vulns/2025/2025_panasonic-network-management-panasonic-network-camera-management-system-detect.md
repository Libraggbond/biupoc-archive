---
title: 'panasonic-network-management: Panasonic Network Camera Management System - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Panasonic Network Management
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/panasonic-network-management.yaml
biupoc_url: https://poc.biu.life/ti/jVFiHgB7k6lVDibRDB-vAbSPQDEPNxP_9UR_D74dCnQTsIt9NHRogg_2iCFIzoq7EFkMi7-2HSniSTqCtunqkvA7rDecCNsPO35CjGBc6Rx9-0IOCwg
references:
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/nuclei/vulnscan/medium/panasonic-network-management.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://www.panasonic.com/mea/en/business/security-solutions/surveillance-solutions-learn/panasonic-cctv/ip-manager-tool.html
- https://www.panasonic.com/mea/en/business/security-solutions/surveillance-solutions-learn/panasonic-cctv/top.html
---

# panasonic-network-management: Panasonic Network Camera Management System - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jVFiHgB7k6lVDibRDB-vAbSPQDEPNxP_9UR_D74dCnQTsIt9NHRogg_2iCFIzoq7EFkMi7-2HSniSTqCtunqkvA7rDecCNsPO35CjGBc6Rx9-0IOCwg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Panasonic Network Management
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Panasonic Network Camera Management System page with live views was detected.

## PoC

```yaml
id: panasonic-network-management

info:
  name: Panasonic Network Camera Management System - Detect
  author: dhiyaneshDk
  severity: medium
  description: Panasonic Network Camera Management System page with live views was detected.
  reference:
    - https://www.exploit-db.com/ghdb/6487
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: iot,camera,panasonic,edb,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/config/cam_portal.cgi"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<TITLE>Panasonic Network Camera Management System</TITLE>'
        part: body

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100d9a7b6cb6fdb62dbfe7500fcd449a56368ffee5b5758946b4b0ab9250a0e54db022012e4067ad46bbbe97fbb85d672ab6e9826d343d87e9b52b7e435cf8d18a3a7a8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_panasonic-network-management-panasonic-network-camera-management-system-detect.yaml`](../../pocs/2025/2025_panasonic-network-management-panasonic-network-camera-management-system-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/panasonic-network-management.yaml
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/nuclei/vulnscan/medium/panasonic-network-management.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://www.panasonic.com/mea/en/business/security-solutions/surveillance-solutions-learn/panasonic-cctv/ip-manager-tool.html
- https://www.panasonic.com/mea/en/business/security-solutions/surveillance-solutions-learn/panasonic-cctv/top.html
