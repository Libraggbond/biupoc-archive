---
title: 'phpipam-installer: PHP IPAM Installation Page - Exposed'
cve: ''
severity: 高危
type: ''
vendor: phpipam
product: phpipam installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/phpipam-installer.yaml
biupoc_url: https://poc.biu.life/ti/YAXOOkDer0PzEiL7Q8wVEjqxPgZrCFeYWOWsrIh0Ad1REFgVGmLIffCQOyDptsp7EN0OP0BK999TUixV49TccXsBTeia-G2lu4t2
references:
- https://www.scribd.com/document/750003702/nykaa
- https://mygit.osfipin.com/release/152181209
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/phpipam-installer.yaml
- https://phpipam.net/documents/installation/
- https://vuldb.com/vuln/302113
- https://nvd.nist.gov/vuln/detail/CVE-2024-55093
---

# phpipam-installer: PHP IPAM Installation Page - Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YAXOOkDer0PzEiL7Q8wVEjqxPgZrCFeYWOWsrIh0Ad1REFgVGmLIffCQOyDptsp7EN0OP0BK999TUixV49TccXsBTeia-G2lu4t2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：phpipam installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

PHP IPAM is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: phpipam-installer

info:
  name: PHP IPAM Installation Page - Exposed
  author: DhiyaneshDK
  severity: high
  description: |
    PHP IPAM is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:phpipam:phpipam:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: phpipam
    product: phpipam
    shodan-query: html:"phpipam installation wizard"
  tags: misconfig,exposure,install,phpipam,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/index.php?page=install"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>phpipam installation</title>"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100daa7db9bcba495b86db19898aedd1f40d39cb800d7e6b38c7e9f50ee947802ce0221008ad1ade2092a8236f512793627dd3e89ccddbc9aaf29ba095d93fc7af4755176:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_phpipam-installer-php-ipam-installation-page-exposed.yaml`](../../pocs/2025/2025_phpipam-installer-php-ipam-installation-page-exposed.yaml)


## 参考链接

- https://www.scribd.com/document/750003702/nykaa
- https://mygit.osfipin.com/release/152181209
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/phpipam-installer.yaml
- https://phpipam.net/documents/installation/
- https://vuldb.com/vuln/302113
- https://nvd.nist.gov/vuln/detail/CVE-2024-55093
