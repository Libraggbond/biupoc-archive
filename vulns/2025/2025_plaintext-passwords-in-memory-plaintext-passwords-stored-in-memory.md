---
title: 'plaintext-passwords-in-memory: Plaintext Passwords Stored in Memory'
cve: ''
severity: 高危
type: ''
vendor: ''
product: plaintext-passwords-in-memory
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/plaintext-passwords-in-memory.yaml
biupoc_url: https://poc.biu.life/ti/ZEl7P6_v6v0T3l-RLotbecf7I6PZfrws7AhjJjynhskieY0QlSHXiW3MhH62etfbmYJCO3HM211u49GRdmXgLex-toAFLj5xV7_f
references:
- https://www.malwarebytes.com/blog/news/2026/05/microsoft-says-edges-plaintext-password-behavior-is-by-design
- https://www.threatlocker.com/blog/microsoft-edge-is-keeping-your-passwords-in-plaintext-memory-heres-what-that-actually-means
- https://www.zdnet.com/article/microsoft-edge-passwords-ram-plaintext/
- https://www.pcmag.com/news/researcher-finds-microsoft-edge-stored-passwords-load-in-plaintext
- https://www.windowscentral.com/microsoft/microsoft-edge-will-load-all-your-passwords-into-memory-in-plaintext-but-microsoft-says-its-not-a-security-concern
- https://github.com/L1v1ng0ffTh3L4N/EdgeSavedPasswordsDumper/tree/main/EdgeSavedPasswordsDumper
- https://www.pcworld.com/article/3131805/microsoft-edge-stores-your-passwords-in-plaintext-ram-on-purpose.html
- https://owasp.org/www-community/vulnerabilities/Password_Plaintext_Storage
- https://cwe.mitre.org/data/definitions/256.html
---

# plaintext-passwords-in-memory: Plaintext Passwords Stored in Memory

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZEl7P6_v6v0T3l-RLotbecf7I6PZfrws7AhjJjynhskieY0QlSHXiW3MhH62etfbmYJCO3HM211u49GRdmXgLex-toAFLj5xV7_f) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：plaintext-passwords-in-memory
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if passwords are stored in memory in plaintext, potentially exposing sensitive information to unauthorized memory access.

## PoC

```yaml
id: plaintext-passwords-in-memory

info:
  name: Plaintext Passwords Stored in Memory
  author: princechaddha
  severity: high
  description: Checks if passwords are stored in memory in plaintext, potentially exposing sensitive information to unauthorized memory access.
  impact: |
    Storing passwords in plaintext in memory can expose sensitive credentials to attackers who gain access to memory dumps or can read memory directly, leading to unauthorized access and data breaches.
  remediation: |
    Ensure that all sensitive data, especially passwords, are stored in memory in an encrypted or hashed format to mitigate the risk of exposure.
  tags: windows,security,credentials,windows-audit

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
      if ((Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\SecurityProviders\WDigest' -Name 'UseLogonCredential' -ErrorAction SilentlyContinue).UseLogonCredential -eq 1) { "Plaintext passwords are stored in memory." }

    matchers:
      - type: word
        words:
          - "Plaintext passwords are stored in memory."
# digest: 4b0a0048304602210096f5a69a7eb5f990f7b6990997bbe801df7482b8883d6e9153360b9ed49d8df80221008946a1d10b3516bfdfd8925376bbbf0a091ac7236f0d6e223bbf5b3de884ed8a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_plaintext-passwords-in-memory-plaintext-passwords-stored-in-memory.yaml`](../../pocs/2025/2025_plaintext-passwords-in-memory-plaintext-passwords-stored-in-memory.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/plaintext-passwords-in-memory.yaml
- https://www.malwarebytes.com/blog/news/2026/05/microsoft-says-edges-plaintext-password-behavior-is-by-design
- https://www.threatlocker.com/blog/microsoft-edge-is-keeping-your-passwords-in-plaintext-memory-heres-what-that-actually-means
- https://www.zdnet.com/article/microsoft-edge-passwords-ram-plaintext/
- https://www.pcmag.com/news/researcher-finds-microsoft-edge-stored-passwords-load-in-plaintext
- https://www.windowscentral.com/microsoft/microsoft-edge-will-load-all-your-passwords-into-memory-in-plaintext-but-microsoft-says-its-not-a-security-concern
- https://github.com/L1v1ng0ffTh3L4N/EdgeSavedPasswordsDumper/tree/main/EdgeSavedPasswordsDumper
- https://www.pcworld.com/article/3131805/microsoft-edge-stores-your-passwords-in-plaintext-ram-on-purpose.html
- https://owasp.org/www-community/vulnerabilities/Password_Plaintext_Storage
- https://cwe.mitre.org/data/definitions/256.html
