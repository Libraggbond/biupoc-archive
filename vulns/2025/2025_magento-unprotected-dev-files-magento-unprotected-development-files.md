---
title: 'magento-unprotected-dev-files: Magento Unprotected development files'
cve: ''
severity: 高危
type: ''
vendor: magento
product: Magento
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/magento/magento-unprotected-dev-files.yaml
biupoc_url: https://poc.biu.life/ti/FpiESOqI6F-N91sIgGlkzCtxQMGgfWqdiKRd6QnTUe8r69wS8KlF9qAVZeZd0qVWM7pDLHm3ol3AGITqrycJoKZL4zBbUNA17qw
references:
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/bugs.txt
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/all.txt
- https://magento.stackexchange.com/questions/153482/mage-report-unprotected-development-files
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
---

# magento-unprotected-dev-files: Magento Unprotected development files

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FpiESOqI6F-N91sIgGlkzCtxQMGgfWqdiKRd6QnTUe8r69wS8KlF9qAVZeZd0qVWM7pDLHm3ol3AGITqrycJoKZL4zBbUNA17qw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Magento
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Magento version 1.9.2.x includes /dev directories or files that might reveal your passwords and other sensitive information. The /dev directories and files are not protected by default. According to Magento, "these tests are not supposed to end up on production servers".

## PoC

```yaml
id: magento-unprotected-dev-files

info:
  name: Magento Unprotected development files
  author: TechbrunchFR
  severity: high
  description: Magento version 1.9.2.x includes /dev directories or files that might reveal your passwords and other sensitive information. The /dev directories and files are not protected by default. According to Magento, "these tests are not supposed to end up on production servers".
  reference:
    - https://support.hypernode.com/en/support/solutions/articles/48001153348-how-to-secure-your-data-using-encryption-and-hashing
  classification:
    cpe: cpe:2.3:a:magento:magento:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: magento
    product: magento
    shodan-query: http.component:"Magento"
  tags: magento,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/dev/tests/functional/credentials.xml.dist'
      - '{{BaseURL}}/dev/tests/functional/etc/config.xml.dist'

    matchers:
      - type: dsl
        dsl:
          - 'contains(body, "Magento")'
          - 'contains(body, "replace xmlns:xsi=")'
          - 'contains(body, "<field path=")'
          - 'contains(tolower(header), "application/xml") || contains(tolower(header), "application/octet-stream")'
          - 'status_code == 200'
        condition: and

      - type: dsl
        dsl:
          - 'contains(body, "Magento")'
          - 'contains(body, "config xmlns:xsi")'
          - 'contains(body, "<application>")'
          - 'contains(body, "<install>")'
          - 'contains(tolower(header), "application/xml") || contains(tolower(header), "application/octet-stream")'
          - 'status_code == 200'
        condition: and
# digest: 4a0a00473045022100dad129d0e9f4cc13a09976c702b1056c0457de6ae4ab52bad7979fd5d21c54b8022011ed3dc001a021b7a08d84b70557aaefd68a099f2c704959332d3f8bcc112b15:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_magento-unprotected-dev-files-magento-unprotected-development-files.yaml`](../../pocs/2025/2025_magento-unprotected-dev-files-magento-unprotected-development-files.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/magento/magento-unprotected-dev-files.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/bugs.txt
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/all.txt
- https://magento.stackexchange.com/questions/153482/mage-report-unprotected-development-files
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
