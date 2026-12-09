---
title: 'credential-guard-disabled: Credential Guard Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Credential Guard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/credential-guard-disabled.yaml
biupoc_url: https://poc.biu.life/ti/ALYTwB3uS84r3B-IjtA0ygz4b03NuiBnEd2UdLLbEP2-Y50WoQeZjfoXJsrhIy3pDZpaW5ej5165oc-j3BZbNm7R
references:
- https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/configure
- https://www.ninjaone.com/blog/verify-credential-guard-in-windows/
- https://www.reddit.com/r/sysadmin/comments/1d4y5pl/credential_guard_running_after_being_disabled/
- https://superuser.com/questions/1756354/windows-defender-credential-guard-does-not-allow-using-saved-credentials-for-r
- https://learn.microsoft.com/en-us/answers/questions/3914695/credential-guard-service-not-running-but-enabled
- https://www.tenforums.com/tutorials/68935-enable-disable-credential-guard-windows-10-a.html
- https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB2030392
- https://www.atera.com/blog/how-to-verify-if-credential-guard-is-enabled-or-disabled/
- https://blog.thomasmarcussen.com/windows-11-security-boost-credential-guard-and-hvci-now-default/
- https://www.tenable.com/audits/items/CIS_Microsoft_Intune_for_Windows_10_v3.0.1_Next_Generation_Windows_Security.audit:08191a671c476bf909f50a601d00b511
---

# credential-guard-disabled: Credential Guard Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ALYTwB3uS84r3B-IjtA0ygz4b03NuiBnEd2UdLLbEP2-Y50WoQeZjfoXJsrhIy3pDZpaW5ej5165oc-j3BZbNm7R) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Credential Guard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies if Windows Defender Credential Guard is disabled, reducing protection against credential theft.

## PoC

```yaml
id: credential-guard-disabled

info:
  name: Credential Guard Not Enabled
  author: princechaddha
  severity: high
  description: Verifies if Windows Defender Credential Guard is disabled, reducing protection against credential theft.
  impact: |
    Disabling Credential Guard reduces protection against modern credential theft techniques.
  remediation: |
    Enable Credential Guard to enhance security against credential theft.
  tags: credential-guard,code,windows-audit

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
      Get-CimInstance -ClassName Win32_DeviceGuard -Namespace root\Microsoft\Windows\DeviceGuard

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "AvailableSecurityProperties"

      - type: word
        words:
          - "Credential Guard"
        negative: true
# digest: 4a0a0047304502203261335cdf45385c7848f22615e426c459b8732ba8a186602fe7b71e232cf84302210081c1fcb69f908e7b29a0f6fb35e0aa71568f108c734ce0d4a1d844f8d3ee3ed1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_credential-guard-disabled-credential-guard-not-enabled.yaml`](../../pocs/2025/2025_credential-guard-disabled-credential-guard-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/credential-guard-disabled.yaml
- https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/configure
- https://www.ninjaone.com/blog/verify-credential-guard-in-windows/
- https://www.reddit.com/r/sysadmin/comments/1d4y5pl/credential_guard_running_after_being_disabled/
- https://superuser.com/questions/1756354/windows-defender-credential-guard-does-not-allow-using-saved-credentials-for-r
- https://learn.microsoft.com/en-us/answers/questions/3914695/credential-guard-service-not-running-but-enabled
- https://www.tenforums.com/tutorials/68935-enable-disable-credential-guard-windows-10-a.html
- https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB2030392
- https://www.atera.com/blog/how-to-verify-if-credential-guard-is-enabled-or-disabled/
- https://blog.thomasmarcussen.com/windows-11-security-boost-credential-guard-and-hvci-now-default/
- https://www.tenable.com/audits/items/CIS_Microsoft_Intune_for_Windows_10_v3.0.1_Next_Generation_Windows_Security.audit:08191a671c476bf909f50a601d00b511
