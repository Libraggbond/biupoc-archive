---
title: 'getsimple-installation: GetSimple CMS - Installer'
cve: ''
severity: 高危
type: ''
vendor: get-simple.
product: GetSimple CMS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/getsimple-installation.yaml
biupoc_url: https://poc.biu.life/ti/8NzGAbh4RILYJQWJ8kBJgr0aymLJz64hsJX7gQx81bM02LIYjskfGbA_3ih26jeoYEa1Crcx0s6i2uJpM_sM3Dw
references:
- https://getsimple-ce.ovh/download
- https://www.pair.com/support/kb/getsimple-cms/
- https://www.youtube.com/watch?v=2i9-PSuJvkM
- http://developrx.com/installing-getsimple-cms/
- https://www.howtoforge.com/tutorial/how-to-install-getsimple-cms-on-ubuntu/
- https://cloudblast.io/article/How-to-Install-GetSimple-CMS-on-Debian-Latest
- https://github.com/GetSimpleCMS/GetSimpleCMS/blob/master/admin/install.php
- https://www.youtube.com/watch?v=49HcEJeTyoU
- https://installatron.com/getsimple
- https://get-simple.info/
- https://github.com/GetSimpleCMS-CE
- https://en.wikipedia.org/wiki/GetSimple_CMS
---

# getsimple-installation: GetSimple CMS - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8NzGAbh4RILYJQWJ8kBJgr0aymLJz64hsJX7gQx81bM02LIYjskfGbA_3ih26jeoYEa1Crcx0s6i2uJpM_sM3Dw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：GetSimple CMS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

GetSimple CMS installer was found.

## PoC

```yaml
id: getsimple-installation

info:
  name: GetSimple CMS - Installer
  author: princechaddha
  severity: critical
  description: GetSimple CMS installer was found.
  reference:
    - http://get-simple.info/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:H/A:H
    cvss-score: 9.4
    cwe-id: CWE-284
  metadata:
    max-request: 1
  tags: getsimple,exposure,installer,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/admin/install.php"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>GetSimple &raquo; Installation</title>"
          - "PHP Version"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d24aa2d6b3b917cf25a098c9df65250e6a480641f758056d15c97d2a3f22036f022100cf88ea21991691b71a773972c112c76e01008571f4fdba5af5e93b34a29f5331:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_getsimple-installation-getsimple-cms-installer.yaml`](../../pocs/2025/2025_getsimple-installation-getsimple-cms-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/getsimple-installation.yaml
- https://getsimple-ce.ovh/download
- https://www.pair.com/support/kb/getsimple-cms/
- https://www.youtube.com/watch?v=2i9-PSuJvkM
- http://developrx.com/installing-getsimple-cms/
- https://www.howtoforge.com/tutorial/how-to-install-getsimple-cms-on-ubuntu/
- https://cloudblast.io/article/How-to-Install-GetSimple-CMS-on-Debian-Latest
- https://github.com/GetSimpleCMS/GetSimpleCMS/blob/master/admin/install.php
- https://www.youtube.com/watch?v=49HcEJeTyoU
- https://installatron.com/getsimple
- https://get-simple.info/
- https://github.com/GetSimpleCMS-CE
- https://en.wikipedia.org/wiki/GetSimple_CMS
