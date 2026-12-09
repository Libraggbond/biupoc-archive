---
title: 'weak-ssl-tls-protocols-enabled: Weak SSL/TLS Protocols Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Weak SSL TLS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/weak-ssl-tls-protocols-enabled.yaml
biupoc_url: https://poc.biu.life/ti/RQ-ryTHtjE3-NYwyu65co0fP-9FZ7DSvAITY2LFSy6_Ym_rqpl6U3B8AGxsUIhqUkeyRHe5od9xdpxZqgQS7vgLUrVfYiwmYPA
references:
- https://support.securityscorecard.com/hc/en-us/articles/24041133801115-SSL-TLS-Service-Supports-Weak-Protocol
- https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/operations/manage-ssl-protocols-in-ad-fs
- https://serverfault.com/questions/1027239/disable-weak-ssl-protocols-on-windows-server-2016
- https://www.upguard.com/blog/weak-ssl
- https://grok.lsu.edu/article.aspx?articleid=17596
- https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/09-Testing_for_Weak_Cryptography/01-Testing_for_Weak_SSL_TLS_Ciphers_Insufficient_Transport_Layer_Protection
- https://support.globalsign.com/ssl/troubleshooting/how-enable-or-disable-ssl-and-tls-versions
- https://www.rapid7.com/blog/post/2018/03/29/how-to-detect-weak-ssl-tls-encryption/
- https://docs.paloaltonetworks.com/content/techdocs/en_US/network-security/decryption/administration/troubleshooting-decryption/identify-weak-tls-protocols-cipher-suites
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/sast-policies/javascript-policies/sast-policy-77
---

# weak-ssl-tls-protocols-enabled: Weak SSL/TLS Protocols Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RQ-ryTHtjE3-NYwyu65co0fP-9FZ7DSvAITY2LFSy6_Ym_rqpl6U3B8AGxsUIhqUkeyRHe5od9xdpxZqgQS7vgLUrVfYiwmYPA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Weak SSL TLS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if weak SSL/TLS protocols (such as SSLv2 or SSLv3) are enabled on the system.

## PoC

```yaml
id: weak-ssl-tls-protocols-enabled

info:
  name: Weak SSL/TLS Protocols Enabled
  author: princechaddha
  severity: critical
  description: Checks if weak SSL/TLS protocols (such as SSLv2 or SSLv3) are enabled on the system.
  impact: |
    Weak SSL/TLS protocols are vulnerable to attacks, which could compromise the confidentiality and integrity of communications.
  remediation: |
    Disable weak SSL/TLS protocols like SSLv2 and SSLv3 and enforce the use of stronger versions such as TLS 1.2 or higher.
  tags: windows,ssl,tls,protocol,code,windows-audit

self-contained: true

code:
  - pre-condition: |
      IsWindows();
    engine:
      - powershell.exe
    args:
      - -ExecutionPolicy
      - Bypass
    pattern: "*.ps1"
    source: |
      $protocols = Get-ChildItem -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\SecurityProviders\SCHANNEL\Protocols' -ErrorAction SilentlyContinue; if ($protocols.Name -contains 'SSL 2.0' -or $protocols.Name -contains 'SSL 3.0') { Write-Output 'Weak SSL/TLS protocols enabled'; }

    matchers:
      - type: word
        words:
          - "Weak SSL/TLS protocols enabled"
# digest: 4b0a00483046022100cf1c0b5be9b792058c1770dd5965a88da3c9487acabe2424693b234d549ab21a022100d35219e610f3c86080d975a4ff25a2f849fb10e67f231b4d4b60a9dbf6516bc2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_weak-ssl-tls-protocols-enabled-weak-ssl-tls-protocols-enabled.yaml`](../../pocs/2025/2025_weak-ssl-tls-protocols-enabled-weak-ssl-tls-protocols-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/weak-ssl-tls-protocols-enabled.yaml
- https://support.securityscorecard.com/hc/en-us/articles/24041133801115-SSL-TLS-Service-Supports-Weak-Protocol
- https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/operations/manage-ssl-protocols-in-ad-fs
- https://serverfault.com/questions/1027239/disable-weak-ssl-protocols-on-windows-server-2016
- https://www.upguard.com/blog/weak-ssl
- https://grok.lsu.edu/article.aspx?articleid=17596
- https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/09-Testing_for_Weak_Cryptography/01-Testing_for_Weak_SSL_TLS_Ciphers_Insufficient_Transport_Layer_Protection
- https://support.globalsign.com/ssl/troubleshooting/how-enable-or-disable-ssl-and-tls-versions
- https://www.rapid7.com/blog/post/2018/03/29/how-to-detect-weak-ssl-tls-encryption/
- https://docs.paloaltonetworks.com/content/techdocs/en_US/network-security/decryption/administration/troubleshooting-decryption/identify-weak-tls-protocols-cipher-suites
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/sast-policies/javascript-policies/sast-policy-77
