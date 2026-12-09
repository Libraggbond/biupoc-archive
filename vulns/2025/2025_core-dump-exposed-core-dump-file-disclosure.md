---
title: 'core-dump: Exposed Core Dump - File Disclosure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: core-dump
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/core-dump.yaml
biupoc_url: https://poc.biu.life/ti/qxiu9dHkzOllRDevY1JN-P6ecBlasDzsh6v0QHQHEODoY6DewDrkOQEXhaNKy-T9X6BK7fBUKnD2O2weVKU9iIF3
references:
- https://www.acunetix.com/vulnerabilities/web/core-dump-file/
- https://blog.qualys.com/vulnerabilities-threat-research/2025/05/29/qualys-tru-discovers-two-local-information-disclosure-vulnerabilities-in-apport-and-systemd-coredump-cve-2025-5054-and-cve-2025-4598
- https://nvd.nist.gov/vuln/detail/CVE-2025-4598
- https://access.redhat.com/security/cve/cve-2025-4598
- https://thehackernews.com/2025/05/new-linux-flaws-allow-password-hash.html
- https://cwe.mitre.org/data/definitions/528.html
- https://www.scribd.com/document/750003702/nykaa
- https://securityaffairs.com/178464/hacking/two-linux-flaws-can-lead-to-the-disclosure-of-sensitive-data.html
---

# core-dump: Exposed Core Dump - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qxiu9dHkzOllRDevY1JN-P6ecBlasDzsh6v0QHQHEODoY6DewDrkOQEXhaNKy-T9X6BK7fBUKnD2O2weVKU9iIF3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：core-dump
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Exposed Core Dump internal file is disclosed.

## PoC

```yaml
id: core-dump

info:
  name: Exposed Core Dump - File Disclosure
  author: kazet
  severity: medium
  description: Exposed Core Dump internal file is disclosed.
  reference:
    - https://github.com/hannob/snallygaster/blob/4c5a9b54501f64da96787c2a2e3a12ce2e09c1ab/snallygaster#L295
  metadata:
    verified: true
    max-request: 1
  tags: exposure,files,core-dump,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/core"

    matchers:
      - type: regex
        regex:
          - '^\x7fELF'
# digest: 4a0a00473045022100be7ff9d63a1d24f95470ba6acc1e8c042f62be26ab7bed4cfb8ac2466eb1cf1602200c8870bb5314612fd31c0b5d1217182eed2f3a88d479b5b7c9a35b8823e5b756:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_core-dump-exposed-core-dump-file-disclosure.yaml`](../../pocs/2025/2025_core-dump-exposed-core-dump-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/core-dump.yaml
- https://www.acunetix.com/vulnerabilities/web/core-dump-file/
- https://blog.qualys.com/vulnerabilities-threat-research/2025/05/29/qualys-tru-discovers-two-local-information-disclosure-vulnerabilities-in-apport-and-systemd-coredump-cve-2025-5054-and-cve-2025-4598
- https://nvd.nist.gov/vuln/detail/CVE-2025-4598
- https://access.redhat.com/security/cve/cve-2025-4598
- https://thehackernews.com/2025/05/new-linux-flaws-allow-password-hash.html
- https://cwe.mitre.org/data/definitions/528.html
- https://www.scribd.com/document/750003702/nykaa
- https://securityaffairs.com/178464/hacking/two-linux-flaws-can-lead-to-the-disclosure-of-sensitive-data.html
