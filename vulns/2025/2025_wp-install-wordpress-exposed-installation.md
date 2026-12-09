---
title: 'wp-install: WordPress Exposed Installation'
cve: ''
severity: 高危
type: ''
vendor: wordpress
product: WordPress
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/wp-install.yaml
biupoc_url: https://poc.biu.life/ti/gIuKw08HJyFBZU5akQt2kVp9SXNQZbCOF0DkUyK8siduyDeCnayz2Qq8sxogsJ6Tum-KNSgvcwTCA9G6Y8I
references:
- https://github.com/georgknabl/wordpress-installation-attack
- https://medium.com/@srilakivarma/%EF%B8%8F-%EF%B8%8F-how-i-hacked-a-wordpress-setup-and-gain-admin-privilege-and-got-paid-for-it-98a49433519f
- https://www.exploit-db.com/exploits/18417
- https://developer.wordpress.org/advanced-administration/before-install/howto-install/
- https://pantheon.io/learning-center/wordpress/install-with-wp-cli
- https://www.scribd.com/document/750003702/nykaa
---

# wp-install: WordPress Exposed Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gIuKw08HJyFBZU5akQt2kVp9SXNQZbCOF0DkUyK8siduyDeCnayz2Qq8sxogsJ6Tum-KNSgvcwTCA9G6Y8I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：WordPress
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Wordpress installation files have been detected

## PoC

```yaml
id: wp-install

info:
  name: WordPress Exposed Installation
  author: princechaddha,0xpugal
  severity: critical
  description: Wordpress installation files have been detected
  reference:
    - https://smaranchand.com.np/2020/04/misconfigured-wordpress-takeover-to-remote-code-execution/
    - https://x.com/0xPugal/status/1610315762392268802
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:H/A:H
    cvss-score: 9.4
    cwe-id: CWE-284
  metadata:
    max-request: 1
  tags: misconfig,panel,wordpress,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wp-admin/install.php?step=1"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>WordPress &rsaquo; Installation</title>"
          - "Site Title"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022035fa9a03c2f5f87fa0766f05d201ae1d2bf72313f34ae35e53b4f9064cd41b8502203a870ee8626f24b354e1006089dc8dd930cbb56bcae0d9071fc439264defb0fe:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wp-install-wordpress-exposed-installation.yaml`](../../pocs/2025/2025_wp-install-wordpress-exposed-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/wp-install.yaml
- https://github.com/georgknabl/wordpress-installation-attack
- https://medium.com/@srilakivarma/%EF%B8%8F-%EF%B8%8F-how-i-hacked-a-wordpress-setup-and-gain-admin-privilege-and-got-paid-for-it-98a49433519f
- https://www.exploit-db.com/exploits/18417
- https://developer.wordpress.org/advanced-administration/before-install/howto-install/
- https://pantheon.io/learning-center/wordpress/install-with-wp-cli
- https://www.scribd.com/document/750003702/nykaa
