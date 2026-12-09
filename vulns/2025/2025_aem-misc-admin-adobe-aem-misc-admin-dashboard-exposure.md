---
title: 'aem-misc-admin: Adobe AEM Misc Admin Dashboard Exposure'
cve: ''
severity: 高危
type: ''
vendor: adobe
product: Adobe AEM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-misc-admin.yaml
biupoc_url: https://poc.biu.life/ti/w3uebgx4In2S6Fhj2_2Ngwky8f6SzoczDGxrXjGMIJ3n0PP6M5ImJRX2YJ5mNamDSOB245TKawu1op3VyWPfv_dJq2K9IUAUQmFw
references:
- https://x.com/DhiyaneshDK/status/1565785561222512641
- https://www.linkedin.com/posts/cicilia-tjernstr%C3%B6m-a5872157_complete-external-attack-surface-management-activity-6979673662790467584-PLtz
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/panch0r3d/nuclei-templates/blob/master/AEM_misconfig.yaml
---

# aem-misc-admin: Adobe AEM Misc Admin Dashboard Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/w3uebgx4In2S6Fhj2_2Ngwky8f6SzoczDGxrXjGMIJ3n0PP6M5ImJRX2YJ5mNamDSOB245TKawu1op3VyWPfv_dJq2K9IUAUQmFw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Adobe AEM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Adobe AEM Misc Admin Dashboard is exposed.

## PoC

```yaml
id: aem-misc-admin

info:
  name: Adobe AEM Misc Admin Dashboard Exposure
  author: dhiyaneshDk
  severity: high
  description: Adobe AEM Misc Admin Dashboard is exposed.
  reference:
    - https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/aem2.txt
  metadata:
    verified: true
    max-request: 9
    shodan-query:
      - http.title:"AEM Sign In"
      - http.component:"Adobe Experience Manager"
  tags: misconfig,aem,adobe,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}{{paths}}"
    payloads:
      paths:
        - "/miscadmin"
        - "/mcmadmin#/content/dashboard"
        - "/miscadmin#/etc/mobile"
        - "/miscadmin#/etc/segmentation"
        - "/miscadmin#/etc/blueprints"
        - "/miscadmin#/etc/designs"
        - "/miscadmin#/etc/importers"
        - "/miscadmin#/etc/reports"
        - "/miscadmin#/etc/msm/rolloutconfigs"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>AEM Tools</title>'
          - '<title>AEM MCM</title>'
        condition: or

      - type: word
        part: header
        words:
          - text/html

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100b52f9bf8edf11ca172696460f9acec567d30bd51c36c805a81985a041357df9c02204d77df08dd384ca744c1ed99ddb6556d350e8f28323b07838d33def443e2affd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aem-misc-admin-adobe-aem-misc-admin-dashboard-exposure.yaml`](../../pocs/2025/2025_aem-misc-admin-adobe-aem-misc-admin-dashboard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-misc-admin.yaml
- https://x.com/DhiyaneshDK/status/1565785561222512641
- https://www.linkedin.com/posts/cicilia-tjernstr%C3%B6m-a5872157_complete-external-attack-surface-management-activity-6979673662790467584-PLtz
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/panch0r3d/nuclei-templates/blob/master/AEM_misconfig.yaml
