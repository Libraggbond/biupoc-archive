---
title: 'jwt-token: JWT Token Disclosure'
cve: ''
severity: ''
type: ''
vendor: ''
product: jwt-token
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/generic/jwt-token.yaml
biupoc_url: https://poc.biu.life/ti/UqNyCT4jz3VVn7pKorhbaYXBHbPyr65M1EQvczEDN2XWLnJhbPGgqxJQCgBxu0MxmUMVAg
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/ce21-suite/ce21-suite-220-jwt-token-disclosure
- https://cve.imfht.com/detail/CVE-2024-10285
- https://zeropath.com/blog/cve-2025-11008-ce21-suite-wordpress-plugin-sensitive-info-exposure
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/generic/jwt-token.yaml
- https://www.cybersecurity-help.cz/vdb/SB2023062227
- https://portswigger.net/web-security/jwt
- https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/06-Session_Management_Testing/10-Testing_JSON_Web_Tokens
- https://medium.com/@monethic/security-issues-in-jwt-tokens-d98b1afca423
---

# jwt-token: JWT Token Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UqNyCT4jz3VVn7pKorhbaYXBHbPyr65M1EQvczEDN2XWLnJhbPGgqxJQCgBxu0MxmUMVAg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：jwt-token
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: jwt-token

info:
  name: JWT Token Disclosure
  author: Ice3man
  severity: unknown
  metadata:
    max-request: 1
  tags: exposure,token,generic,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    extractors:
      - type: regex
        part: body
        regex:
          - 'eyJ[a-zA-Z0-9]{10,}\.eyJ[a-zA-Z0-9]{10,}\.[a-zA-Z0-9_\-]{10,}'
# digest: 4a0a0047304502201f71fbdc4874e4eb5198e4937d1ca04268180574e638145ce9b8bffb3dadeb86022100cc8128b01e3c4d0ce97716821687256572c866dca8307a1073e9fce76de7c670:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jwt-token-jwt-token-disclosure.yaml`](../../pocs/2025/2025_jwt-token-jwt-token-disclosure.yaml)


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/ce21-suite/ce21-suite-220-jwt-token-disclosure
- https://cve.imfht.com/detail/CVE-2024-10285
- https://zeropath.com/blog/cve-2025-11008-ce21-suite-wordpress-plugin-sensitive-info-exposure
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/generic/jwt-token.yaml
- https://www.cybersecurity-help.cz/vdb/SB2023062227
- https://portswigger.net/web-security/jwt
- https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/06-Session_Management_Testing/10-Testing_JSON_Web_Tokens
- https://medium.com/@monethic/security-issues-in-jwt-tokens-d98b1afca423
