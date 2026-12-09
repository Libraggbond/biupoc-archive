---
title: 'zenphoto-setup: Zenphoto <1.5 Installer - Detect'
cve: ''
severity: 高危
type: ''
vendor: zenphoto
product: Zenphoto
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/zenphoto-setup.yaml
biupoc_url: https://poc.biu.life/ti/KlSrDh-HWlAjtwtPHUACFaiA3JyzxjBbY0OASyylrbo-dOdgYo-vOMszXduraHRWocVtEDDPlOwU7Y7YmO9VFgQ8
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://www.zenphoto.org/news/installation-and-upgrading/
- https://www.zenphoto.org/news/re-running-setup-files/
- https://github.com/zenphoto/zenphoto
- https://forum.zenphoto.org/discussion/1410958/zenphoto-install-1-5-9
---

# zenphoto-setup: Zenphoto <1.5 Installer - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KlSrDh-HWlAjtwtPHUACFaiA3JyzxjBbY0OASyylrbo-dOdgYo-vOMszXduraHRWocVtEDDPlOwU7Y7YmO9VFgQ8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Zenphoto
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Zenphoto setup page before version 1.5 is susceptible to sensitive information disclosure due to misconfiguration.

## PoC

```yaml
id: zenphoto-setup

info:
  name: Zenphoto <1.5 Installer - Detect
  author: pdteam
  severity: critical
  description: Zenphoto setup page before version 1.5 is susceptible to sensitive information disclosure due to misconfiguration.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:H/A:H
    cvss-score: 9.4
    cwe-id: CWE-284
    cpe: cpe:2.3:a:zenphoto:zenphoto:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 4
    shodan-query: title:"Zenphoto install"
    product: zenphoto
    vendor: zenphoto
  tags: misconfig,panel,zenphoto,setup,installer,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/zp-core/setup/index.php'
      - '{{BaseURL}}/zp/zp-core/setup/index.php'
      - '{{BaseURL}}/gallery/zp-core/setup/index.php'
      - '{{BaseURL}}/zenphoto/zp-core/setup/index.php'

    stop-at-first-match: true
    matchers:
      - type: word
        part: body
        words:
          - Welcome to Zenphoto! This page will set up Zenphoto
# digest: 4a0a00473045022100ddb65d5a5d7e4b2ee255ddf766a6c45f97d636816fb6925b6c0dc087c471d3de02203fbe92c461dc2a18d3d435b780d9a66ad14c2658e43d0b16dccd247fb687e0da:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_zenphoto-setup-zenphoto-1-5-installer-detect.yaml`](../../pocs/2025/2025_zenphoto-setup-zenphoto-1-5-installer-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/zenphoto-setup.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://www.zenphoto.org/news/installation-and-upgrading/
- https://www.zenphoto.org/news/re-running-setup-files/
- https://github.com/zenphoto/zenphoto
- https://forum.zenphoto.org/discussion/1410958/zenphoto-install-1-5-9
