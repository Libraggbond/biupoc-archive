---
title: 'insecure-cipher-suites-enabled: Insecure Cipher Suites Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: insecure cipher suites enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/insecure-cipher-suites-enabled.yaml
biupoc_url: https://poc.biu.life/ti/Ye4NYUWQZonpV3rUuxUo3qzxWcuwpwgfFIBbR0ZF6wmh8RjnLbgd0KcTEhZj45V-uM3jzuUJiHkePK_xqsxdxtSWNavjsg
references:
- https://learn.microsoft.com/en-us/windows-server/security/tls/manage-tls
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/weak-ciphers-enabled
- https://www.acunetix.com/vulnerabilities/web/tls-ssl-weak-cipher-suites/
- https://learn.microsoft.com/en-us/windows/win32/secauthn/tls-cipher-suites-in-windows-server-2022
- https://community.cloudflare.com/t/insecure-ciphers-which-ssl-will-fix/574985
- https://github.com/dask/distributed/issues/6558
- https://www.keyfactor.com/blog/cipher-suites-explained/
- https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/09-Testing_for_Weak_Cryptography/01-Testing_for_Weak_SSL_TLS_Ciphers_Insufficient_Transport_Layer_Protection
- https://developers.cloudflare.com/ssl/edge-certificates/additional-options/cipher-suites/
- https://en.wikipedia.org/wiki/Cipher_suite
---

# insecure-cipher-suites-enabled: Insecure Cipher Suites Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ye4NYUWQZonpV3rUuxUo3qzxWcuwpwgfFIBbR0ZF6wmh8RjnLbgd0KcTEhZj45V-uM3jzuUJiHkePK_xqsxdxtSWNavjsg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：insecure cipher suites enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if insecure cipher suites are enabled.

## PoC

```yaml
id: insecure-cipher-suites-enabled

info:
  name: Insecure Cipher Suites Enabled
  author: princechaddha
  severity: high
  description: Checks if insecure cipher suites are enabled.
  impact: |
    Enabling insecure cipher suites can lead to weak encryption, making it easier for attackers to decrypt sensitive data.
  remediation: |
    Disable insecure cipher suites such as those using RC4 or DES encryption.
  tags: windows,cipher,security,code,windows-audit

self-contained: true

code:
  - pre-condition: |
      IsWindows();
    engine:
      - powershell
      - powershell.exe
    args:
      - -ExecutionPolicy
      - Bypass
    pattern: "*.ps1"
    source: |
      Get-TlsCipherSuite | Where-Object { $_.CipherSuite -match "RC4|DES" }

    matchers:
      - type: word
        words:
          - "RC4"
          - "DES"
# digest: 4b0a00483046022100c8c0243b7d1940e5ae14f38ab3c8850ac5ba56c32c6545c11319795894977a44022100d252922a324aea3df543c0cc832b3ad876730b89373101d4e9c5dc67a6a758a6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_insecure-cipher-suites-enabled-insecure-cipher-suites-enabled.yaml`](../../pocs/2025/2025_insecure-cipher-suites-enabled-insecure-cipher-suites-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/insecure-cipher-suites-enabled.yaml
- https://learn.microsoft.com/en-us/windows-server/security/tls/manage-tls
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/weak-ciphers-enabled
- https://www.acunetix.com/vulnerabilities/web/tls-ssl-weak-cipher-suites/
- https://learn.microsoft.com/en-us/windows/win32/secauthn/tls-cipher-suites-in-windows-server-2022
- https://community.cloudflare.com/t/insecure-ciphers-which-ssl-will-fix/574985
- https://github.com/dask/distributed/issues/6558
- https://www.keyfactor.com/blog/cipher-suites-explained/
- https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/09-Testing_for_Weak_Cryptography/01-Testing_for_Weak_SSL_TLS_Ciphers_Insufficient_Transport_Layer_Protection
- https://developers.cloudflare.com/ssl/edge-certificates/additional-options/cipher-suites/
- https://en.wikipedia.org/wiki/Cipher_suite
