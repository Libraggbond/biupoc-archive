---
title: 'weak-csp-detect: Weak Content Security Policy - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: weak-csp-detect
published: '2025-12-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/weak-csp-detect.yaml
biupoc_url: https://poc.biu.life/ti/NWYFfL6QKDtvI7-rlIWGFLUjMUkGFjD0g9rq_oS2B74Apd1lOeCNaLEckfL2vtvxpPulKR8xUq16gYHJQDx0VdwxGGSXj38igVxK
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2022/CVE-2022-XXXX/weak-csp-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.5
- https://github.com/projectdiscovery/nuclei-templates/pull/15123
- https://cve.imfht.com/poc_detail/796b056dd66d41b328abd4ddbb0424282dd84595
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/weak-nonce-detected-in-content-security-policy-csp-declaration
- https://www.acunetix.com/vulnerabilities/web/weak-nonce-detected-in-content-security-policy-csp-declaration/
- https://csp-evaluator.withgoogle.com/
- https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html
- https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP
---

# weak-csp-detect: Weak Content Security Policy - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NWYFfL6QKDtvI7-rlIWGFLUjMUkGFjD0g9rq_oS2B74Apd1lOeCNaLEckfL2vtvxpPulKR8xUq16gYHJQDx0VdwxGGSXj38igVxK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：weak-csp-detect
- **收录日期**：2025-12-02
- **PoC 状态**：Public

## 描述

Detected misconfigured CSP directives containing unsafe and overly permissive keywords that weakened resource loading restrictions. This configuration allowed high-risk script behaviors, resulting in reduced protection against XSS attacks.

## PoC

```yaml
id: weak-csp-detect

info:
  name: Weak Content Security Policy  - Detect
  author: pussycat0x
  severity: low
  description: |
    Detected misconfigured CSP directives containing unsafe and overly permissive keywords that weakened resource loading restrictions. This configuration allowed high-risk script behaviors, resulting in reduced protection against XSS attacks.
  reference:
    - https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy/script-src
    - https://content-security-policy.com/
  metadata:
    max-request: 1
    verified: true
  tags: csp,misconfig,headers

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: header
        words:
          - "Content-Security-Policy"
        case-insensitive: true

      - type: regex
        part: header
        regex:
          - "(?i)script-src[^;]*(?:https:|'unsafe-inline'|'unsafe-eval'|'unsafe-hashes'|\\*|data:|blob:)[^;]*(?:;|$)"
          - "(?i)default-src[^;]*(?:https:|'unsafe-inline'|'unsafe-eval|'unsafe-hashes'|\\*|data:|blob:)[^;]*(?:;|$)"

    extractors:
      - type: regex
        part: header
        name: script-src-directive
        group: 1
        regex:
          - '(?i)(script-src[^;]+)'

      - type: regex
        part: header
        name: default-src-directive
        group: 1
        regex:
          - '(?i)(default-src[^;]+)'
# digest: 4a0a00473045022100f43f54497afd0fbc120aa3ca0b4078642fd9436ce2e131025ab454a7955001d8022043f0bac59d8824b260456a47a981c6d07284d7bf803d162dad8db45880eeb0f5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_weak-csp-detect-weak-content-security-policy-detect.yaml`](../../pocs/2025/2025_weak-csp-detect-weak-content-security-policy-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/weak-csp-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2022/CVE-2022-XXXX/weak-csp-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.5
- https://github.com/projectdiscovery/nuclei-templates/pull/15123
- https://cve.imfht.com/poc_detail/796b056dd66d41b328abd4ddbb0424282dd84595
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/weak-nonce-detected-in-content-security-policy-csp-declaration
- https://www.acunetix.com/vulnerabilities/web/weak-nonce-detected-in-content-security-policy-csp-declaration/
- https://csp-evaluator.withgoogle.com/
- https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html
- https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP
