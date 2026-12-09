---
title: 'allow-untrusted-certificates: System Allows Untrusted Certificates'
cve: ''
severity: 中危
type: ''
vendor: ''
product: allow untrusted certificates
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/allow-untrusted-certificates.yaml
biupoc_url: https://poc.biu.life/ti/wwipZufp_JCWuwrciJ5tFX_mx9zpN4tOuR67rJ2m5iTm46bo70fr0H6Q25D5NuYqV077q2FL_CZgbO6n_XXh7UB1W6A7DvBU
references:
- https://www.reddit.com/r/fortinet/comments/14pojpg/allow_untrusted_ssl_certificates_in_sslssh/
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/certificates-and-public-key-infrastructure-pki/valid-root-ca-certificates-untrusted
- https://community.cloudflare.com/t/allow-untrusted-ssl-certificate/481249
- https://www.sslmarket.com/ssl/trusted-and-untrusted-certificate
- https://techdocs.broadcom.com/us/en/symantec-security-software/web-and-network-security/edge-swg/7-4/getting-started/page-help-configuration/page-help-services/page-help-ssl-proxy-settings/ssl-proxy/ssl-preserve-untrusted.html
- https://cloudradius.com/solved-security-error-untrusted-server-certificate/
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/ssl-untrusted-root-certificate
- https://superuser.com/questions/734110/is-it-safe-to-add-an-untrusted-certificate-to-trusted-root-certification-authori
---

# allow-untrusted-certificates: System Allows Untrusted Certificates

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wwipZufp_JCWuwrciJ5tFX_mx9zpN4tOuR67rJ2m5iTm46bo70fr0H6Q25D5NuYqV077q2FL_CZgbO6n_XXh7UB1W6A7DvBU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：allow untrusted certificates
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the system allows untrusted certificates to be installed.

## PoC

```yaml
id: allow-untrusted-certificates

info:
  name: System Allows Untrusted Certificates
  author: princechaddha
  severity: medium
  description: Checks if the system allows untrusted certificates to be installed.
  impact: |
    Installing untrusted certificates can lead to man-in-the-middle attacks and data theft.
  remediation: |
    Ensure that untrusted certificates are blocked and only allow trusted certificates to be installed.
  tags: certificates,untrusted,code,windows-audit

self-contained: true

code:
  - pre-condition: |
      IsWindows();
    engine:
      - powershell
      - powershell.exe
    pattern: "*.ps1"
    source: |
      $certs = Get-ChildItem -Path Cert:\CurrentUser\Disallowed; if ($certs.Count -gt 0) { "Misconfigured certificates detected:`n" + ($certs.Subject -join "`n") } else { "No untrusted certificates detected." }

    matchers:
      - type: word
        words:
          - "Misconfigured certificates detected"
# digest: 490a00463044022037ccc8b7b278209cac3d7a3c509ae602ca7450ddb8140b3f7b309b6fddbf548302203cc568d0773a006016cfa825bdb24569e971fb5833708a232f8100d5497718ad:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_allow-untrusted-certificates-system-allows-untrusted-certificates.yaml`](../../pocs/2025/2025_allow-untrusted-certificates-system-allows-untrusted-certificates.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/allow-untrusted-certificates.yaml
- https://www.reddit.com/r/fortinet/comments/14pojpg/allow_untrusted_ssl_certificates_in_sslssh/
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/certificates-and-public-key-infrastructure-pki/valid-root-ca-certificates-untrusted
- https://community.cloudflare.com/t/allow-untrusted-ssl-certificate/481249
- https://www.sslmarket.com/ssl/trusted-and-untrusted-certificate
- https://techdocs.broadcom.com/us/en/symantec-security-software/web-and-network-security/edge-swg/7-4/getting-started/page-help-configuration/page-help-services/page-help-ssl-proxy-settings/ssl-proxy/ssl-preserve-untrusted.html
- https://cloudradius.com/solved-security-error-untrusted-server-certificate/
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/ssl-untrusted-root-certificate
- https://superuser.com/questions/734110/is-it-safe-to-add-an-untrusted-certificate-to-trusted-root-certification-authori
