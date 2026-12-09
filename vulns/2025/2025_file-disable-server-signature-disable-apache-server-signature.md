---
title: 'file-disable-server-signature: Disable Apache Server Signature'
cve: ''
severity: 中危
type: ''
vendor: apache
product: Apache
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/apache/file-disable-server-signature.yaml
biupoc_url: https://poc.biu.life/ti/uFGg6HZ7gOlBzKtoQt0ywpkHiZALhXgBII-RfYztIZxsUOhii9is637E17v5DHKeWcnRqMrNj6VWfxezI_LwAIWINq1UyXI
references:
- https://stackoverflow.com/questions/76800281/disable-apache-web-server-signature-from-displaying-in-browser
- https://solvps.com/disable-apache-server-signature-via-htaccess-linux-server/
- https://www.geeksforgeeks.org/techtips/how-to-hide-apache-server-signatures/
- https://serverfault.com/questions/616396/serversignature-in-apache
- https://www.atlantic.net/dedicated-server-hosting/how-to-disable-apache-server-signature-on-centos-8/
- https://www.petefreitag.com/blog/servertokens-serversignature/
- https://www.cyberciti.biz/faq/rhel-centos-hide-httpd-version/
- https://httpd.apache.org/docs/2.4/server-wide.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
---

# file-disable-server-signature: Disable Apache Server Signature

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uFGg6HZ7gOlBzKtoQt0ywpkHiZALhXgBII-RfYztIZxsUOhii9is637E17v5DHKeWcnRqMrNj6VWfxezI_LwAIWINq1UyXI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Apache
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Disabling the server signature prevents Apache from revealing version details in error pages.

## PoC

```yaml
id: file-disable-server-signature

info:
  name: Disable Apache Server Signature
  author: pussycat0x
  severity: medium
  description: |
    Disabling the server signature prevents Apache from revealing version details in error pages.
  remediation: |
    Set 'ServerSignature Off' in the Apache configuration file and restart the service.
  reference:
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
          - "ServerSignature Off"
        negative: true
# digest: 4a0a00473045022100ebb890b598dd9ceffe26853fdb13d617b979c44ce622dcfbde9671a8499648a9022038c2035d9d0c65a6849a9b5d191ed5276181f3083268a8d7b7fea83acfa42a45:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-disable-server-signature-disable-apache-server-signature.yaml`](../../pocs/2025/2025_file-disable-server-signature-disable-apache-server-signature.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/apache/file-disable-server-signature.yaml
- https://stackoverflow.com/questions/76800281/disable-apache-web-server-signature-from-displaying-in-browser
- https://solvps.com/disable-apache-server-signature-via-htaccess-linux-server/
- https://www.geeksforgeeks.org/techtips/how-to-hide-apache-server-signatures/
- https://serverfault.com/questions/616396/serversignature-in-apache
- https://www.atlantic.net/dedicated-server-hosting/how-to-disable-apache-server-signature-on-centos-8/
- https://www.petefreitag.com/blog/servertokens-serversignature/
- https://www.cyberciti.biz/faq/rhel-centos-hide-httpd-version/
- https://httpd.apache.org/docs/2.4/server-wide.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
