---
title: 'wp-config-setup: WordPress Setup Configuration'
cve: ''
severity: 高危
type: ''
vendor: wordpress
product: WordPress
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wp-config-setup.yaml
biupoc_url: https://poc.biu.life/ti/ulu7Wh2V1DSl1Vhd4SjBXDZPwv1fBf3YTPwPeeDcWiJeoiCcSyZ3m4J8sgYF-CUT1rIJ0WGoTi-2aDbpv5SRRA
references:
- https://developer.wordpress.org/advanced-administration/wordpress/wp-config/
- https://developer.wordpress.org/advanced-administration/before-install/howto-install/
- https://ubuntu.com/tutorials/install-and-configure-wordpress
- https://docs.pantheon.io/guides/php/wp-config-php
- https://www.greengeeks.com/glossary/wp_config-php/
- https://artbees.net/blog/configuring-wordpress-in-wpconfig-php-file/
- https://woocommerce.com/document/understanding-wordpress-wp-config-php-file/
- https://wpmudev.com/blog/wordpress-wp-config-file-guide/
- https://kinsta.com/blog/wp-config-php/
- https://solidwp.com/blog/wordpress-wp-config-php-file-explained/
- https://deliciousbrains.com/developers-guide-to-wpconfig/
- https://www.scalahosting.com/blog/wordpress-manual-installation-and-wp-config-php-optimization/
---

# wp-config-setup: WordPress Setup Configuration

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ulu7Wh2V1DSl1Vhd4SjBXDZPwv1fBf3YTPwPeeDcWiJeoiCcSyZ3m4J8sgYF-CUT1rIJ0WGoTi-2aDbpv5SRRA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：WordPress
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Exposed Wordpress Setup Configuration.

## PoC

```yaml
id: wp-config-setup

info:
  name: WordPress Setup Configuration
  author: princechaddha
  severity: high
  description: Exposed Wordpress Setup Configuration.
  reference:
    - https://smaranchand.com.np/2020/04/misconfigured-wordpress-takeover-to-remote-code-execution/
  metadata:
    max-request: 1
  tags: wordpress,setup,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wp-admin/setup-config.php?step=1"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Below you should enter your database connection details."

      - type: status
        status:
          - 200
# digest: 4a0a0047304502204a718f464b0e7ec8478c9b44de18c6c5c8d858a1aa561fcc0b9a3328db7ad486022100817d05f3d301ebe0b3b7d7ec2faef7753096baa5a5ea28787574547ff88d5f1d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wp-config-setup-wordpress-setup-configuration.yaml`](../../pocs/2025/2025_wp-config-setup-wordpress-setup-configuration.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wp-config-setup.yaml
- https://developer.wordpress.org/advanced-administration/wordpress/wp-config/
- https://developer.wordpress.org/advanced-administration/before-install/howto-install/
- https://ubuntu.com/tutorials/install-and-configure-wordpress
- https://docs.pantheon.io/guides/php/wp-config-php
- https://www.greengeeks.com/glossary/wp_config-php/
- https://artbees.net/blog/configuring-wordpress-in-wpconfig-php-file/
- https://woocommerce.com/document/understanding-wordpress-wp-config-php-file/
- https://wpmudev.com/blog/wordpress-wp-config-file-guide/
- https://kinsta.com/blog/wp-config-php/
- https://solidwp.com/blog/wordpress-wp-config-php-file-explained/
- https://deliciousbrains.com/developers-guide-to-wpconfig/
- https://www.scalahosting.com/blog/wordpress-manual-installation-and-wp-config-php-optimization/
