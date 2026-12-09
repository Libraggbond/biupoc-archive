---
title: 'exposed-pki-cert: Exposed Internal PKI Infrastructure - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Exposed Internal PKI Infrastructure
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/exposed-pki-cert.yaml
biupoc_url: https://poc.biu.life/ti/yRevfvQLB6iR6OiP9zTOk8UqFB-lfI7XZ2kDZ5i7g_xAIFbT20oIGsMlnM_GrVHNdf3JD-yTfy7aafsoe56wk8C7ud-znuYpHg1D0V4eKN0
references:
- https://gist.github.com/nullenc0de/b31ec44c612bdabef98f3d92e2a4b307
- https://pentest-tools.com/vulnerabilities-exploits/exposed-internal-pki-infrastructure_25830
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
---

# exposed-pki-cert: Exposed Internal PKI Infrastructure - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yRevfvQLB6iR6OiP9zTOk8UqFB-lfI7XZ2kDZ5i7g_xAIFbT20oIGsMlnM_GrVHNdf3JD-yTfy7aafsoe56wk8C7ud-znuYpHg1D0V4eKN0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Exposed Internal PKI Infrastructure
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed internal PKI infrastructure including CRL distribution points and OCSP responders

## PoC

```yaml
id: exposed-pki-cert

info:
  name: Exposed Internal PKI Infrastructure - Detect
  author: nullenc0de
  severity: high
  description: |
    Detects exposed internal PKI infrastructure including CRL distribution points and OCSP responders
  metadata:
    verified: true
    max-request: 10
  tags: pki,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}{{paths}}"

    payloads:
      paths:
        - "/"
        - "/certsrv/"
        - "/pki/"
        - "/PKI/"
        - "/crl/"
        - "/CRL/"
        - "/.well-known/pki-validation/"
        - "/ocsp/"
        - "/CertEnroll/"
        - "/CertSrv/"

    stop-at-first-match: true
    host-redirects: true
    max-redirects: 2

    matchers-condition: or
    matchers:
      - type: dsl
        dsl:
          - 'contains_any(body, "Certificate Services", "CRL Distribution Point", "OCSP Responder")'
          - '!regex("(?i)^\\s*This is an OCSP responder\\.?\\s*$", body)'
        condition: and

      - type: regex
        regex:
          - '\\bCN=[A-Za-z0-9-]+-CA\\b'
          - '(?i)href\s*=\s*"[^"]+\.(?:crl|cer|p7b)"'

    extractors:
      - type: regex
        name: certificate_details
        regex:
          - 'CN=[A-Za-z0-9-]+-CA'
          - 'O=[A-Za-z0-9 ]+'
          - 'OU=[A-Za-z0-9 ]+'
# digest: 490a00463044022064e85761643bdce114bff0ec9fecda36293cb7ea7ed79b6313ef46ed7567f3ca02205744b10e40ee476989e9d68dc7307bd9fd6c24c56286ba262fa64fa37916d47b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-pki-cert-exposed-internal-pki-infrastructure-detect.yaml`](../../pocs/2025/2025_exposed-pki-cert-exposed-internal-pki-infrastructure-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/exposed-pki-cert.yaml
- https://gist.github.com/nullenc0de/b31ec44c612bdabef98f3d92e2a4b307
- https://pentest-tools.com/vulnerabilities-exploits/exposed-internal-pki-infrastructure_25830
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
