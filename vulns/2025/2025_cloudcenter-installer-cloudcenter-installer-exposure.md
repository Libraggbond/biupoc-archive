---
title: 'cloudcenter-installer: CloudCenter Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: cisco
product: cloudcenter-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/cloudcenter-installer.yaml
biupoc_url: https://poc.biu.life/ti/tY79I9TRtsVfxFG5YMy4AsFBbe6VK3GETg6PiW97ZOlWIAsc5ZdAZu2E1GcxU4Gz71-irQSn2voGN94iNHsSRVA
references:
- https://www.scribd.com/document/750003702/nykaa
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20161221-cco.html
- https://www.securityweek.com/cisco-cloudcenter-orchestrator-flaw-exploited-attacks/
- https://www.cisco.com/c/dam/en/us/td/docs/cloud-systems-management/cloudcenter/CloudCenterPlatform-4-10.pdf
- https://www.cisco.com/c/dam/en/us/td/docs/cloud-systems-management/cloudcenter-suite/Overview-and-Installation/CCS-5-1.pdf
---

# cloudcenter-installer: CloudCenter Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tY79I9TRtsVfxFG5YMy4AsFBbe6VK3GETg6PiW97ZOlWIAsc5ZdAZu2E1GcxU4Gz71-irQSn2voGN94iNHsSRVA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：cloudcenter-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

CloudCenter is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: cloudcenter-installer

info:
  name: CloudCenter Installer Exposure
  author: pussycat0x
  severity: high
  description: CloudCenter is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:cisco:cloudcenter:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: cisco
    product: cloudcenter
    shodan-query: title:"CloudCenter Installer"
  tags: misconfig,cisco,cloudcenter,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>CloudCenter Installer'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100fa8e2089c1fdaff13185e3a14c7050e73ecd8fd1de42dce36620214c7c558d8f02202af5e6fbf1d9a268d6da1ec8c14d3d3bebc6f84a4a02b5181a9bebd1ebdfc321:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudcenter-installer-cloudcenter-installer-exposure.yaml`](../../pocs/2025/2025_cloudcenter-installer-cloudcenter-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/cloudcenter-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20161221-cco.html
- https://www.securityweek.com/cisco-cloudcenter-orchestrator-flaw-exploited-attacks/
- https://www.cisco.com/c/dam/en/us/td/docs/cloud-systems-management/cloudcenter/CloudCenterPlatform-4-10.pdf
- https://www.cisco.com/c/dam/en/us/td/docs/cloud-systems-management/cloudcenter-suite/Overview-and-Installation/CCS-5-1.pdf
