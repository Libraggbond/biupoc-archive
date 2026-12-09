---
title: 'phpmyfaq-installer: phpMyFAQ Installation - Exposure'
cve: ''
severity: 高危
type: ''
vendor: phpmyfaq
product: phpmyfaq-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/phpmyfaq-installer.yaml
biupoc_url: https://poc.biu.life/ti/Af5Ud_dgl5H0RTMOc3gGVvzbJWvA-2FIpi6k0LOZ2CIeGhz03E5uta2FrnEpE2QSlBM0h7XOPIAEVEK-FdP8pkRoUCtEMsFs
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://mygit.osfipin.com/release/157148884
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/thorsten/phpMyFAQ
- https://github.com/geo-chen/phpMyFAQ
- https://phpmyfaq.readthedocs.io/en/main/installation/
- https://www.phpmyfaq.de/download/
- https://github.com/projectdiscovery/nuclei-templates/releases
---

# phpmyfaq-installer: phpMyFAQ Installation - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Af5Ud_dgl5H0RTMOc3gGVvzbJWvA-2FIpi6k0LOZ2CIeGhz03E5uta2FrnEpE2QSlBM0h7XOPIAEVEK-FdP8pkRoUCtEMsFs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：phpmyfaq-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

phpMyFAQ installation is exposed.

## PoC

```yaml
id: phpmyfaq-installer

info:
  name: phpMyFAQ Installation - Exposure
  author: ritikchaddha
  severity: high
  description: phpMyFAQ installation is exposed.
  classification:
    cpe: cpe:2.3:a:phpmyfaq:phpmyfaq:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: phpmyfaq
    product: phpmyfaq
    fofa-query: "phpMyFAQ-setup"
  tags: misconfig,phpmyfaq,install,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup/index.php"

    matchers-condition: or
    matchers:
      - type: word
        part: body
        words:
          - '<title>phpMyFAQ'
          - 'Setup</title>'
        condition: and

      - type: word
        part: header
        words:
          - 'phpmyfaq-setup'
# digest: 490a0046304402203fcd96df8e84c7b39e879f347a8ad2c13dac99bd40088d128879836265500abf02201940fe60e89c13128e076f6db2f0ba8105996bd5de747f6b78aaa6e932fd84ab:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_phpmyfaq-installer-phpmyfaq-installation-exposure.yaml`](../../pocs/2025/2025_phpmyfaq-installer-phpmyfaq-installation-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/phpmyfaq-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://mygit.osfipin.com/release/157148884
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/thorsten/phpMyFAQ
- https://github.com/geo-chen/phpMyFAQ
- https://phpmyfaq.readthedocs.io/en/main/installation/
- https://www.phpmyfaq.de/download/
- https://github.com/projectdiscovery/nuclei-templates/releases
