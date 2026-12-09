---
title: 'lm-ntlmv1-authentication-enabled: LM and NTLMv1 Authentication Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: lm-ntlmv1
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/lm-ntlmv1-authentication-enabled.yaml
biupoc_url: https://poc.biu.life/ti/z0pQywO3TK8kv1ovJG4xcyJNQwAg2fVY4RXcdkMbUv4l_Rxb1qxzLg8avOGO7eE6u-SjqLWNw9NWpIvZ0JJ2mUA0reUHJhL65a5xBPmCJQ
references:
- https://support.microsoft.com/en-us/topic/security-guidance-for-ntlmv1-and-lm-network-authentication-da2168b6-4a31-0088-fb03-f081acde6e73
- https://www.tenable.com/plugins/nessus/63478
- https://techcommunity.microsoft.com/blog/coreinfrastructureandsecurityblog/active-directory-hardening-series---part-1-%E2%80%93-disabling-ntlmv1/3934787
- https://serverfault.com/questions/821935/how-to-stop-ntlm-v1-authentication-from-being-accepted-in-a-windows-environment
- https://4sysops.com/archives/audit-and-disable-ntlmv1/
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/windows-security/audit-domain-controller-ntlmv1
- https://en.wikipedia.org/wiki/NTLM
- https://www.silverfort.com/blog/guide-to-eliminating-ntlm-completely-from-your-environment/
- https://services.dartmouth.edu/TDClient/1806/Portal/KB/ArticleDet?ID=136495
- https://community.spiceworks.com/t/windows-ntlm-change-the-lmcompatibilitylevel-setting-to-3-or-higher/948540
---

# lm-ntlmv1-authentication-enabled: LM and NTLMv1 Authentication Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z0pQywO3TK8kv1ovJG4xcyJNQwAg2fVY4RXcdkMbUv4l_Rxb1qxzLg8avOGO7eE6u-SjqLWNw9NWpIvZ0JJ2mUA0reUHJhL65a5xBPmCJQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：lm-ntlmv1
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if LM and NTLMv1 authentication protocols are enabled, which are insecure.

## PoC

```yaml
id: lm-ntlmv1-authentication-enabled

info:
  name: LM and NTLMv1 Authentication Enabled
  author: princechaddha
  severity: high
  description: Checks if LM and NTLMv1 authentication protocols are enabled, which are insecure.
  impact: |
    Legacy authentication methods such as LM and NTLMv1 are vulnerable to brute-force and pass-the-hash attacks.
  remediation: |
    Disable LM and NTLMv1 and enforce NTLMv2 or Kerberos for secure authentication.
  tags: lm,ntlmv1,authentication,code,windows-audit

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
      $level = (Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\Lsa' -Name 'LmCompatibilityLevel' -ErrorAction SilentlyContinue).LmCompatibilityLevel; if ($level -lt 3 -or $level -eq $null) { if ($level -eq $null) {"LM Compatibility Level is not set"} else {"LM Compatibility Level is misconfigured (current value: $level)"}} else {"LM Compatibility Level is securely configured (current value: $level)"}

    matchers:
      - type: word
        words:
          - "LM Compatibility Level is misconfigured"
# digest: 4b0a00483046022100954b92d860fbf494ecc64eef5b9818703ce1d5aaccce547cfdb14e5734965e2c022100f5ff6b06bcbfb54a62a4a36b9b0155f8ee32a58244a575533716a39a1acff1c2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_lm-ntlmv1-authentication-enabled-lm-and-ntlmv1-authentication-enabled.yaml`](../../pocs/2025/2025_lm-ntlmv1-authentication-enabled-lm-and-ntlmv1-authentication-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/lm-ntlmv1-authentication-enabled.yaml
- https://support.microsoft.com/en-us/topic/security-guidance-for-ntlmv1-and-lm-network-authentication-da2168b6-4a31-0088-fb03-f081acde6e73
- https://www.tenable.com/plugins/nessus/63478
- https://techcommunity.microsoft.com/blog/coreinfrastructureandsecurityblog/active-directory-hardening-series---part-1-%E2%80%93-disabling-ntlmv1/3934787
- https://serverfault.com/questions/821935/how-to-stop-ntlm-v1-authentication-from-being-accepted-in-a-windows-environment
- https://4sysops.com/archives/audit-and-disable-ntlmv1/
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/windows-security/audit-domain-controller-ntlmv1
- https://en.wikipedia.org/wiki/NTLM
- https://www.silverfort.com/blog/guide-to-eliminating-ntlm-completely-from-your-environment/
- https://services.dartmouth.edu/TDClient/1806/Portal/KB/ArticleDet?ID=136495
- https://community.spiceworks.com/t/windows-ntlm-change-the-lmcompatibilitylevel-setting-to-3-or-higher/948540
