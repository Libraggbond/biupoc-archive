---
title: 'windows-lsa-protection-not-enabled: LSA Protection Not Enabled or Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: windows
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-lsa-protection-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/NSCAl6s94SqxVQw8HNEXe8J8cMSdm8ZoTXLDxxmLRwlk7YD37c73XNdyZUthSl2ziVqnU7BJ-T0X0xKzPg_h6kt5E32wWh6rmf-kxFY5E3gyfc_LND_vSj0
references:
- https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/configuring-additional-lsa-protection
- https://learn.microsoft.com/en-us/answers/questions/4165676/how-to-enable-local-security-authority-(lsa)-prote
- https://itm4n.github.io/lsass-runasppl/
- https://www.reddit.com/r/Windows11/comments/13fgd20/hi_how_to_solve_this_guys/
- https://medium.com/h7w/lsa-protection-bypass-detection-16e8db3ab66c
- https://www.tenable.com/audits/items/CIS_Microsoft_Windows_10_EMS_Gateway_v2.0.0.audit:b1d6483e8901e98aa0005deac649294d
- https://petervanderwoude.nl/post/easier-configuring-additional-lsa-protection/
- https://projectdiscovery.io/blog/windows-security-hardening-and-auditing-nuclei-templates-v10-1-0
- https://www.elevenforum.com/t/enable-or-disable-local-security-authority-lsa-protection-in-windows-11.11104/
- https://www.webnots.com/what-is-local-security-authority-protection-and-how-to-enable-it-in-windows-security/
- https://www.ghacks.net/2023/02/11/how-to-enable-lsa-protection-on-windows-11/
- https://blog.cyberadvisors.com/technical-blog/blog/credential-dumping-protections-part-1-lsa-protection
---

# windows-lsa-protection-not-enabled: LSA Protection Not Enabled or Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NSCAl6s94SqxVQw8HNEXe8J8cMSdm8ZoTXLDxxmLRwlk7YD37c73XNdyZUthSl2ziVqnU7BJ-T0X0xKzPg_h6kt5E32wWh6rmf-kxFY5E3gyfc_LND_vSj0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：windows
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if LSA (Local Security Authority) protection is disabled or not configured.

## PoC

```yaml
id: windows-lsa-protection-not-enabled

info:
  name: LSA Protection Not Enabled or Not Configured
  author: princechaddha
  severity: high
  description: |
    Checks if LSA (Local Security Authority) protection is disabled or not configured.
  impact: |
    Disabling or not configuring LSA protection can allow attackers to perform credential dumping.
  remediation: |
    Enable LSA protection to prevent malicious actors from dumping credentials from the system.
  tags: windows,lsa,code,windows-audit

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
      ($null -eq (Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\Lsa' -Name 'RunAsPPL' -ErrorAction SilentlyContinue).RunAsPPL) -or ((Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\Lsa' -Name 'RunAsPPL' -ErrorAction SilentlyContinue).RunAsPPL -eq 0)

    matchers:
      - type: word
        words:
          - "True"
# digest: 4a0a00473045022100a1bb86f974ecfb5621a75cfff302e746fc588168bd5d7ddca8241c9feb86e05202204cd52ccd67dd536afdbe44a9c23fc3a3181526dbae24f134e57421da6b53c0d5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-lsa-protection-not-enabled-lsa-protection-not-enabled-or-not-configured.yaml`](../../pocs/2025/2025_windows-lsa-protection-not-enabled-lsa-protection-not-enabled-or-not-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-lsa-protection-not-enabled.yaml
- https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/configuring-additional-lsa-protection
- https://learn.microsoft.com/en-us/answers/questions/4165676/how-to-enable-local-security-authority-(lsa)-prote
- https://itm4n.github.io/lsass-runasppl/
- https://www.reddit.com/r/Windows11/comments/13fgd20/hi_how_to_solve_this_guys/
- https://medium.com/h7w/lsa-protection-bypass-detection-16e8db3ab66c
- https://www.tenable.com/audits/items/CIS_Microsoft_Windows_10_EMS_Gateway_v2.0.0.audit:b1d6483e8901e98aa0005deac649294d
- https://petervanderwoude.nl/post/easier-configuring-additional-lsa-protection/
- https://projectdiscovery.io/blog/windows-security-hardening-and-auditing-nuclei-templates-v10-1-0
- https://www.elevenforum.com/t/enable-or-disable-local-security-authority-lsa-protection-in-windows-11.11104/
- https://www.webnots.com/what-is-local-security-authority-protection-and-how-to-enable-it-in-windows-security/
- https://www.ghacks.net/2023/02/11/how-to-enable-lsa-protection-on-windows-11/
- https://blog.cyberadvisors.com/technical-blog/blog/credential-dumping-protections-part-1-lsa-protection
