---
title: 'xoops-installer: XOOPS Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: xoops
product: xoops-installer
published: '2026-07-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/xoops-installer.yaml
biupoc_url: https://poc.biu.life/ti/1t2UJkoDF2_MI-JF1sZu2iP0sVz2he3kBsbL-4ZeiqwLq32jNX0yQKqcy9IqH9iVfe4WU38YqOtMWq0yUtpaZjXfq8Z03XY
references:
- https://installatron.com/xoops/install
- https://xoops.gitbook.io/xoops-installation-guide/chapter-2-introduction
- https://www.acunetix.com/vulnerabilities/web/xoops-exposure-of-sensitive-information-to-an-unauthorized-actor-vulnerability-cve-2011-3822/
- https://www.exploit-db.com/exploits/22389
- https://nvd.nist.gov/vuln/detail/CVE-2023-36217
- https://www.icdsoft.com/en/kb/view/1600_installing_xoops_version_2_5_9
- http://www.xoops.org/modules/core/
- https://sourceforge.net/projects/xoops/
---

# xoops-installer: XOOPS Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1t2UJkoDF2_MI-JF1sZu2iP0sVz2he3kBsbL-4ZeiqwLq32jNX0yQKqcy9IqH9iVfe4WU38YqOtMWq0yUtpaZjXfq8Z03XY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：xoops-installer
- **收录日期**：2026-07-09
- **PoC 状态**：Public

## 描述

Detects exposed XOOPS Installation page.

## PoC

```yaml
id: xoops-installer

info:
  name: XOOPS Installation Page - Exposure
  author: princechaddha
  severity: high
  description: |
    Detects exposed XOOPS Installation page.
  classification:
    cpe: cpe:2.3:a:xoops:xoops:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: xoops
    product: xoops
  tags: misconfig,install,exposure,xoops,vuln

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
# digest: 4a0a00473045022100b5c0140dc3b04634fb6dfe9fa5afcc56ec09dc153ad9bf67054d86c85b3bf47f02204a7f6f85034e949833f1f3e33f9917f8d385087f6b6b7474dfab372694b5a749:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_xoops-installer-xoops-installation-page-exposure.yaml`](../../pocs/2026/2026_xoops-installer-xoops-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/xoops-installer.yaml
- https://installatron.com/xoops/install
- https://xoops.gitbook.io/xoops-installation-guide/chapter-2-introduction
- https://www.acunetix.com/vulnerabilities/web/xoops-exposure-of-sensitive-information-to-an-unauthorized-actor-vulnerability-cve-2011-3822/
- https://www.exploit-db.com/exploits/22389
- https://nvd.nist.gov/vuln/detail/CVE-2023-36217
- https://www.icdsoft.com/en/kb/view/1600_installing_xoops_version_2_5_9
- http://www.xoops.org/modules/core/
- https://sourceforge.net/projects/xoops/
