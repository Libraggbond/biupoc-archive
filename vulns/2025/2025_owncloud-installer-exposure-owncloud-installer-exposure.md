---
title: 'owncloud-installer-exposure: OwnCloud Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: owncloud
product: owncloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/owncloud-installer-exposure.yaml
biupoc_url: https://poc.biu.life/ti/4OqK9uuEbbWiPFlVr7bwwoQZ6BekSaz8-CcoTauZM3XLJg0VZVxIL6DVRfEiX5AHvH-2X38EzuK9YSMTkws00ofL
references:
- https://owncloud.com/security-advisories/disclosure-of-sensitive-credentials-and-configuration-in-containerized-deployments/
- https://www.rapid7.com/blog/post/2023/12/01/etr-cve-2023-49103-critical-information-disclosure-in-owncloud-graph-api/
- https://nvd.nist.gov/vuln/detail/CVE-2023-49103
- https://www.greynoise.io/blog/cve-2023-49103-owncloud-critical-vulnerability-quickly-exploited-in-the-wild
- https://www.bleepingcomputer.com/news/security/hackers-start-exploiting-critical-owncloud-flaw-patch-now/
- https://arstechnica.com/security/2023/11/owncloud-vulnerability-with-a-maximum-10-severity-rating-comes-under-mass-exploitation/
- https://www.cyfirma.com/outofband/owncloud-cve-2023-49103-vulnerability-analysis-and-exploitation/
- https://isc.sans.edu/diary/30432
- https://app.opencve.io/cve/?vendor=owncloud
---

# owncloud-installer-exposure: OwnCloud Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4OqK9uuEbbWiPFlVr7bwwoQZ6BekSaz8-CcoTauZM3XLJg0VZVxIL6DVRfEiX5AHvH-2X38EzuK9YSMTkws00ofL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：owncloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

OwnCloud is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: owncloud-installer-exposure

info:
  name: OwnCloud Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: OwnCloud is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:owncloud:owncloud:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: owncloud
    product: owncloud
    shodan-query: title:"owncloud"
  tags: misconfig,owncloud,exposure,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'
      - '{{BaseURL}}/owncloud/'

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<legend>Create an <strong>admin account</strong>"
          - "ownCloud"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a004730450220465b8fbde0452fbea399a7563e0c4a2ff8c46d6c6c582b62fd1fa0474b98a134022100cd38fdac3029262032b5143e00a736ee1bca72656be0522c021db86621eb8ec4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_owncloud-installer-exposure-owncloud-installer-exposure.yaml`](../../pocs/2025/2025_owncloud-installer-exposure-owncloud-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/owncloud-installer-exposure.yaml
- https://owncloud.com/security-advisories/disclosure-of-sensitive-credentials-and-configuration-in-containerized-deployments/
- https://www.rapid7.com/blog/post/2023/12/01/etr-cve-2023-49103-critical-information-disclosure-in-owncloud-graph-api/
- https://nvd.nist.gov/vuln/detail/CVE-2023-49103
- https://www.greynoise.io/blog/cve-2023-49103-owncloud-critical-vulnerability-quickly-exploited-in-the-wild
- https://www.bleepingcomputer.com/news/security/hackers-start-exploiting-critical-owncloud-flaw-patch-now/
- https://arstechnica.com/security/2023/11/owncloud-vulnerability-with-a-maximum-10-severity-rating-comes-under-mass-exploitation/
- https://www.cyfirma.com/outofband/owncloud-cve-2023-49103-vulnerability-analysis-and-exploitation/
- https://isc.sans.edu/diary/30432
- https://app.opencve.io/cve/?vendor=owncloud
