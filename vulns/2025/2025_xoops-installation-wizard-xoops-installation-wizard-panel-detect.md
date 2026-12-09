---
title: 'xoops-installation-wizard: XOOPS Installation Wizard Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: xoops
product: xoops installation wizard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/xoops/xoops-installation-wizard.yaml
biupoc_url: https://poc.biu.life/ti/uXJI6fH8dI_0ru5PvQw650LXbkZ_iqzCNazoabj5QWv5QHhaGkYTUcpJZYT3V4dVzVRomkxKi9R9mmBllLuVj6Qy4L8ahYQQkuYMkku7nw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/xoops/xoops-installation-wizard.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
---

# xoops-installation-wizard: XOOPS Installation Wizard Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uXJI6fH8dI_0ru5PvQw650LXbkZ_iqzCNazoabj5QWv5QHhaGkYTUcpJZYT3V4dVzVRomkxKi9R9mmBllLuVj6Qy4L8ahYQQkuYMkku7nw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：xoops installation wizard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

XOOPS Installation Wizard panel was detected.

## PoC

```yaml
id: xoops-installation-wizard

info:
  name: XOOPS Installation Wizard Panel - Detect
  author: princechaddha
  severity: low
  description: XOOPS Installation Wizard panel was detected.
  classification:
    cpe: cpe:2.3:a:xoops:xoops:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: xoops
    product: xoops
  tags: panel,xoops,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/page_start.php"

    matchers-condition: and
    matchers:
      - type: regex
        regex:
          - "(?i)(<title>(.*)XOOPS Installation Wizard(.*)</title>)"
          - "(?i)(<title>(.*)XOOPS 安裝精靈(.*)</title>)"
        condition: or
# digest: 4b0a00483046022100fbe4198dedce406709692594ce470948585ef9e91db9b6815a5132d3874535bc022100ffcbb4cc86ed6f0b514696f73b70c45ec216db54c1d68dc5f416ea59b608ce28:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_xoops-installation-wizard-xoops-installation-wizard-panel-detect.yaml`](../../pocs/2025/2025_xoops-installation-wizard-xoops-installation-wizard-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/xoops/xoops-installation-wizard.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/xoops/xoops-installation-wizard.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
