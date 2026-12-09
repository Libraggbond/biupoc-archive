---
title: 'file-disable-server-header: Disable Apache2 Server Header'
cve: ''
severity: 中危
type: ''
vendor: php
product: Apache2
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/apache/file-disable-server-header.yaml
biupoc_url: https://poc.biu.life/ti/idCYHs6brZS4c9EWypGM8OyX3JmiH0B_-AmfmcRWHtvZLZEWH9vEMMtr7KnKLb6kZCVO0AHs_fFK8Tb2MOgH266DUf3T
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://kb.filewave.com/books/linux-tips-and-tricks/page/how-to-disable-apache-version-number-disclosure-on-filewave-server
- https://www.tunetheweb.com/security/http-security-headers/server-header/
- https://stackoverflow.com/questions/35360516/cant-remove-server-apache-header
- https://httpd.apache.org/docs/current/mod/core.html#servertokens
- https://superuser.com/questions/286805/how-to-remove-server-header-from-the-http-response-with-apache
- https://www.inmotionhosting.com/support/server/apache/hide-apache-version-and-linux-os/
- https://access.redhat.com/solutions/101183
---

# file-disable-server-header: Disable Apache2 Server Header

> 数据来源：[BiuPoC](https://poc.biu.life/ti/idCYHs6brZS4c9EWypGM8OyX3JmiH0B_-AmfmcRWHtvZLZEWH9vEMMtr7KnKLb6kZCVO0AHs_fFK8Tb2MOgH266DUf3T) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Apache2
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensures that 'ServerTokens Prod' and 'ServerSignature Off' are correctly set in Apache to prevent server information leakage.

## PoC

```yaml
id: file-disable-server-header

info:
  name: Disable Apache2 Server Header
  author: pussycat0x
  severity: medium
  description: |
    Ensures that 'ServerTokens Prod' and 'ServerSignature Off' are correctly set in Apache to prevent server information leakage.
  remediation: |
    Set 'ServerTokens Prod' and 'ServerSignature Off' in Apache configuration and restart the service.
  reference:
    - https://httpd.apache.org/docs/2.4/mod/core.html#servertokens
    - https://httpd.apache.org/docs/2.4/mod/core.html#serversignature
  metadata:
    verified: true
  tags: audit,config,file,apache,hardening

file:
  - extensions:
      - conf

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<Directory"
          - "<FilesMatch"
        condition: and

      - type: word
        words:
          - "ServerTokens Prod"
          - "ServerSignature Off"
        condition: and
        negative: true
# digest: 4a0a00473045022069c695bf78d378721446f01071fb8472f9be65761bc798e04b782bf32ab0d17a022100e0ef287a95163f2ee1e8b3df27c7990a02da468ecd4cd4890c549ab13e28c4ae:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-disable-server-header-disable-apache2-server-header.yaml`](../../pocs/2025/2025_file-disable-server-header-disable-apache2-server-header.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/apache/file-disable-server-header.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://kb.filewave.com/books/linux-tips-and-tricks/page/how-to-disable-apache-version-number-disclosure-on-filewave-server
- https://www.tunetheweb.com/security/http-security-headers/server-header/
- https://stackoverflow.com/questions/35360516/cant-remove-server-apache-header
- https://httpd.apache.org/docs/current/mod/core.html#servertokens
- https://superuser.com/questions/286805/how-to-remove-server-header-from-the-http-response-with-apache
- https://www.inmotionhosting.com/support/server/apache/hide-apache-version-and-linux-os/
- https://access.redhat.com/solutions/101183
