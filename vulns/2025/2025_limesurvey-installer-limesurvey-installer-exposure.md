---
title: 'limesurvey-installer: Limesurvey Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: limesurvey
product: limesurvey-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/limesurvey-installer.yaml
biupoc_url: https://poc.biu.life/ti/tXM67gcR_BaQ3KCoM7NJTSUqPZYbOLi39Ij1aSRuZdRajpgyApaxncOWalz4Xoub1roIzrB5aU7Vl_HK
references:
- https://s4e.io/tools/limesurvey-installation-page-exposure-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://www.invicti.com/web-application-vulnerabilities/limesurvey-exposure-of-sensitive-information-to-an-unauthorized-actor-vulnerability-cve-2018-7556
- https://nvd.nist.gov/vuln/detail/CVE-2018-7556
- https://vuln.dev/exploiting-limesurvey/
- https://www.limesurvey.org/manual/Installation_-_LimeSurvey_CE
---

# limesurvey-installer: Limesurvey Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tXM67gcR_BaQ3KCoM7NJTSUqPZYbOLi39Ij1aSRuZdRajpgyApaxncOWalz4Xoub1roIzrB5aU7Vl_HK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：limesurvey-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Limesurvey is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: limesurvey-installer

info:
  name: Limesurvey Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: Limesurvey is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:limesurvey:limesurvey:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Limesurvey Installer"
    product: limesurvey
    vendor: limesurvey
  tags: misconfig,limesurvey,install,vuln
http:
  - method: GET
    path:
      - '{{BaseURL}}/index.php?r=installer/welcome'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'LimeSurvey installer'
          - 'Progress'
          - 'Your preferred language will be used through out the installation process'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4b0a004830460221009154e774d079a9b2ba130d3baec9517f3b663831d5e0e26cb64e151411532d34022100f4b10b34919ca37cc28e321c9b2d43745fa6d85449824ed24495288cc1925c70:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_limesurvey-installer-limesurvey-installer-exposure.yaml`](../../pocs/2025/2025_limesurvey-installer-limesurvey-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/limesurvey-installer.yaml
- https://s4e.io/tools/limesurvey-installation-page-exposure-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://www.invicti.com/web-application-vulnerabilities/limesurvey-exposure-of-sensitive-information-to-an-unauthorized-actor-vulnerability-cve-2018-7556
- https://nvd.nist.gov/vuln/detail/CVE-2018-7556
- https://vuln.dev/exploiting-limesurvey/
- https://www.limesurvey.org/manual/Installation_-_LimeSurvey_CE
