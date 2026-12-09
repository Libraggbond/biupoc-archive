---
title: 'librenms-installer: LibreNMS Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: librenms
product: librenms-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/librenms-installer.yaml
biupoc_url: https://poc.biu.life/ti/Z7CPB4zNXY2rKSqcho4wWdSP4o-o66pCiBNVUl4r9DRghty8zTlXCqREPXaA83GF_BsToPI_SOqWjRX2tjrPnKMnxSov7BwQ25M
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/librenms-installer.yaml
- https://docs.librenms.org/Installation/Install-LibreNMS/
- https://www.librenms.org/
---

# librenms-installer: LibreNMS Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z7CPB4zNXY2rKSqcho4wWdSP4o-o66pCiBNVUl4r9DRghty8zTlXCqREPXaA83GF_BsToPI_SOqWjRX2tjrPnKMnxSov7BwQ25M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：librenms-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed LibreNMS installation page.

## PoC

```yaml
id: librenms-installer

info:
  name: LibreNMS Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed LibreNMS installation page.
  reference:
    - https://docs.librenms.org/Installation/Install-LibreNMS/
  classification:
    cpe: cpe:2.3:a:librenms:librenms:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: librenms
    product: librenms
    shodan-query: html:"LibreNMS Install"
  tags: misconfig,install,exposure,librenms,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/checks"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "LibreNMS Install"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502210084c996f0fc093ce78a4cc16438828d079a9cfcfd45ad1bc77855a68f978e90be02207753d018e38eb2639122f98a1e806ee926b65c998b33e1a518cd3d59c824b0c5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_librenms-installer-librenms-installation-page-exposure.yaml`](../../pocs/2025/2025_librenms-installer-librenms-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/librenms-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/librenms-installer.yaml
- https://docs.librenms.org/Installation/Install-LibreNMS/
- https://www.librenms.org/
