---
title: 'opensis-installer: openSIS Installation Wizard'
cve: ''
severity: 高危
type: ''
vendor: os4ed
product: openSIS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/opensis-installer.yaml
biupoc_url: https://poc.biu.life/ti/VtnTqCPHAywuPlIFyTx1lASwx4k2zfA9jc5Y2fBr6CDi5jJHPloqLQsLmzZZlKdfL2Oga5Rkw2vIIxcgsDqsAQ
references:
- https://support.os4ed.com/hc/en-us/articles/201047836-Installation
- https://github.com/OS4ED/openSIS-Classic
- https://github.com/OS4ED/openSIS-Classic/blob/master/docs/openSIS-CE%20Installation%20Guide.pdf
- https://www.opensis.com/
- https://sourceforge.net/projects/opensis-ce/
- https://prioryinstitute.com/sis.prioryinstitute.com/install/index.php
- https://i12bretro.github.io/tutorials/0584.html
- https://www.youtube.com/watch?v=a8aB0GSGMlc
- https://komsanwatching.wordpress.com/2016/02/18/installing-opensis-on-ubuntu/
- https://www.studocu.com/row/document/siaya-institute-of-technology/information-communication-and-technology/open-sis-ce-installation-guide/118311421
---

# opensis-installer: openSIS Installation Wizard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VtnTqCPHAywuPlIFyTx1lASwx4k2zfA9jc5Y2fBr6CDi5jJHPloqLQsLmzZZlKdfL2Oga5Rkw2vIIxcgsDqsAQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：openSIS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

openSIS is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: opensis-installer

info:
  name: openSIS Installation Wizard
  author: DhiyaneshDk
  severity: high
  description: openSIS is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:os4ed:opensis:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: os4ed
    product: opensis
    shodan-query: title:"openSIS"
  tags: misconfig,opensis,install,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/index.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "openSIS Installer"

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502204f262aecdb0d7f3cf23c951d1a1d84ba686740b2a8b1e13db3ddc40be8947363022100d008f453b314b3041858520666ff7fd95dc0d383b007c3bf83a3c161e5a98e3e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_opensis-installer-opensis-installation-wizard.yaml`](../../pocs/2025/2025_opensis-installer-opensis-installation-wizard.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/opensis-installer.yaml
- https://support.os4ed.com/hc/en-us/articles/201047836-Installation
- https://github.com/OS4ED/openSIS-Classic
- https://github.com/OS4ED/openSIS-Classic/blob/master/docs/openSIS-CE%20Installation%20Guide.pdf
- https://www.opensis.com/
- https://sourceforge.net/projects/opensis-ce/
- https://prioryinstitute.com/sis.prioryinstitute.com/install/index.php
- https://i12bretro.github.io/tutorials/0584.html
- https://www.youtube.com/watch?v=a8aB0GSGMlc
- https://komsanwatching.wordpress.com/2016/02/18/installing-opensis-on-ubuntu/
- https://www.studocu.com/row/document/siaya-institute-of-technology/information-communication-and-technology/open-sis-ce-installation-guide/118311421
