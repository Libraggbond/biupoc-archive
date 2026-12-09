---
title: 'joomla-manifest-file: Joomla! Manifest File - Disclosure'
cve: ''
severity: 中危
type: ''
vendor: joomla
product: Joomla! Manifest File
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/miscellaneous/joomla-manifest-file.yaml
biupoc_url: https://poc.biu.life/ti/HUCNFmdCm6P-pq2lCIBV5m577zcSgG7CjDc8aOT-LZpJt44OeFD-59DSSZUyfou9PmypfW5yWTGRWy30kW8BJ8NhWptEjw
references:
- https://s4e.io/tools/joomla-manifest-file-disclosure-scanner
- https://hackertarget.com/joomla-security-testing-guide/
- https://docs.joomla.org/Manifest_files
- https://forum.joomla.org/viewtopic.php?t=911138
- https://www.vulncheck.com/blog/joomla-for-rce
- https://github.com/Acceis/exploit-CVE-2023-23752
- https://www.exploit-db.com/exploits/51334
- https://manual.joomla.org/docs/4.4/building-extensions/install-update/installation/manifest/
- https://developer.joomla.org/security-centre.html
---

# joomla-manifest-file: Joomla! Manifest File - Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HUCNFmdCm6P-pq2lCIBV5m577zcSgG7CjDc8aOT-LZpJt44OeFD-59DSSZUyfou9PmypfW5yWTGRWy30kW8BJ8NhWptEjw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Joomla! Manifest File
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A Joomla! Manifest file was discovered. joomla.xml is a file which stores information about installed Joomla!, such as version, files, and paths.

## PoC

```yaml
id: joomla-manifest-file

info:
  name: Joomla! Manifest File - Disclosure
  author: oppsec
  severity: medium
  description: A Joomla! Manifest file was discovered. joomla.xml is a file which stores information about installed Joomla!, such as version, files, and paths.
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: miscellaneous,misc,joomla,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/administrator/manifests/files/joomla.xml"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "admin@joomla.org"
          - "www.joomla.org"
        condition: and

      - type: word
        part: header
        words:
          - "application/xml"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100e134665f11fb2028ba449390a6288dc269454fb2eddad5bf8c750933592d2771022054c0f4d8c27a9a4683c12ba0f7d63a3165c6c9783a335429375954e1d6530497:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_joomla-manifest-file-joomla-manifest-file-disclosure.yaml`](../../pocs/2025/2025_joomla-manifest-file-joomla-manifest-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/miscellaneous/joomla-manifest-file.yaml
- https://s4e.io/tools/joomla-manifest-file-disclosure-scanner
- https://hackertarget.com/joomla-security-testing-guide/
- https://docs.joomla.org/Manifest_files
- https://forum.joomla.org/viewtopic.php?t=911138
- https://www.vulncheck.com/blog/joomla-for-rce
- https://github.com/Acceis/exploit-CVE-2023-23752
- https://www.exploit-db.com/exploits/51334
- https://manual.joomla.org/docs/4.4/building-extensions/install-update/installation/manifest/
- https://developer.joomla.org/security-centre.html
