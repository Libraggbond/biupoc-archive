---
title: 'custom-xoops-installer: XOOPS Custom - Installation'
cve: ''
severity: 高危
type: ''
vendor: xoops
product: XOOPS Custom
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/custom-xoops-installer.yaml
biupoc_url: https://poc.biu.life/ti/8Mv0XVydJc_3oSS8zN8UlVx_6C0zGr6DI45xUHzGAmhgOEZf5IUqZyynLpV4ksBy1_Jdb_m6Q8rCIl_0zatADzzXTg
references:
- https://mygit.osfipin.com/release/157148884
- https://www.scribd.com/document/750003702/nykaa
- https://xoops.gitbook.io/xoops-install-upgrade/installation/requirements
- https://xoops.org/modules/newbb/reply.php?topic_id=23269
- https://www.linux.com/training-tutorials/install-xoops-powerful-open-source-content-management/
- https://github.com/XoopsDocs/xoops-installation-guide
- https://www.slideshare.net/slideshow/xoops-installation-guide/35205555
- https://xoops.gitbook.io/xoops-install-upgrade/installation/installation/step-13
- https://installatron.com/xoops/install
- https://xoops.gitbook.io/xoops-2-5-9-install-upgrade/first-steps/firststeps/modules
---

# custom-xoops-installer: XOOPS Custom - Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8Mv0XVydJc_3oSS8zN8UlVx_6C0zGr6DI45xUHzGAmhgOEZf5IUqZyynLpV4ksBy1_Jdb_m6Q8rCIl_0zatADzzXTg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：XOOPS Custom
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects the presence of XOOPS Custom installation page.

## PoC

```yaml
id: custom-xoops-installer

info:
  name: XOOPS Custom - Installation
  author: DhiyaneshDK
  severity: high
  description: |
    Detects the presence of XOOPS Custom installation page.
  reference:
    - https://www.exploit-db.com/ghdb/1115
  classification:
    cpe: cpe:2.3:a:xoops:xoops:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: xoops
    product: xoops
    fofa-query: title="XOOPS Custom Installation"
  tags: misconfig,xoops,installer,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/index.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>XOOPS Custom Installation</title>"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100e1fd328a9c57e7f6886f59abbb224f216dc2acaf5bceaa98e1e209e933220d28022100a6ea11dd45c3eabc937053b3c5fbf03f767770e4ed2881e4844d7bbfda3a7ed0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_custom-xoops-installer-xoops-custom-installation.yaml`](../../pocs/2025/2025_custom-xoops-installer-xoops-custom-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/custom-xoops-installer.yaml
- https://mygit.osfipin.com/release/157148884
- https://www.scribd.com/document/750003702/nykaa
- https://xoops.gitbook.io/xoops-install-upgrade/installation/requirements
- https://xoops.org/modules/newbb/reply.php?topic_id=23269
- https://www.linux.com/training-tutorials/install-xoops-powerful-open-source-content-management/
- https://github.com/XoopsDocs/xoops-installation-guide
- https://www.slideshare.net/slideshow/xoops-installation-guide/35205555
- https://xoops.gitbook.io/xoops-install-upgrade/installation/installation/step-13
- https://installatron.com/xoops/install
- https://xoops.gitbook.io/xoops-2-5-9-install-upgrade/first-steps/firststeps/modules
