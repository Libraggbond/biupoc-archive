---
title: 'powershell-script-block-logging-disabled: PowerShell Script Block Logging - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: PowerShell
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/powershell-script-block-logging-disabled.yaml
biupoc_url: https://poc.biu.life/ti/zH-DsE_N1mJwUp-L0MCIZprnXhMQWCndt_cpZAtft-1ILaSQI5jaVjtjEj0TGMgL2EZ9W-TKuztwxE_X4UHvaIpTzcJL1m-UZpBfzQzWastfZss-BE6zc116
references:
- https://www.elastic.co/guide/en/security/8.19/powershell-script-block-logging-disabled.html
- https://www.syxsense.com/securityarticles/windows_policies/syx-1016-11351.html
- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_logging_windows?view=powershell-7.6
- https://github.com/mgeeky/Penetration-Testing-Tools/blob/master/red-teaming/Disable-ScriptLogging.ps1
- https://www.splunk.com/en_us/blog/security/hunting-for-malicious-powershell-using-script-block-logging.html
- https://happycamper84.medium.com/enabling-powershell-scriptblock-and-transcript-logging-68a6ca339794
- https://detection.fyi/sigmahq/sigma/windows/registry/registry_set/registry_set_powershell_logging_disabled/
- https://www.tenable.com/audits/items/CIS_MS_Windows_10_Enterprise_Level_1_v1.5.0.audit:9015b0ad6579877bb9c90d52d7b49074
- https://calcomsoftware.com/ensure-turn-on-powershell-script-block-logging-is-set-to-disabled/
- https://seamlessintelligence.com.au/powershell_script_block_logging.html
---

# powershell-script-block-logging-disabled: PowerShell Script Block Logging - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zH-DsE_N1mJwUp-L0MCIZprnXhMQWCndt_cpZAtft-1ILaSQI5jaVjtjEj0TGMgL2EZ9W-TKuztwxE_X4UHvaIpTzcJL1m-UZpBfzQzWastfZss-BE6zc116) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：PowerShell
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Disabling script block logging reduces visibility into executed scripts, making it harder to detect and investigate malicious PowerShell activity.

## PoC

```yaml
id: powershell-script-block-logging-disabled

info:
  name: PowerShell Script Block Logging - Disabled
  author: JeonSungHyun[nukunga]
  severity: medium
  description: |
    Disabling script block logging reduces visibility into executed scripts, making it harder to detect and investigate malicious PowerShell activity.
  reference:
    - https://www.elastic.co/guide/en/security/7.17/prebuilt-rule-0-16-1-powershell-script-block-logging-disabled.html
  impact: |
    Lack of script block logging allows malicious PowerShell activity to go unnoticed, increasing security risks and reducing forensic capabilities.
  remediation: |
    Enable PowerShell script block logging in Group Policy or Registry.
  tags: windows,powershell,audit,code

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
      $regPath = "HKLM:\Software\Policies\Microsoft\Windows\PowerShell\ScriptBlockLogging"
      $logValue = (Get-ItemProperty -Path $regPath -Name "EnableScriptBlockLogging" -ErrorAction SilentlyContinue).EnableScriptBlockLogging
      if ($logValue -ne 1) {
        Write-Output "PowerShell Script Block Logging is disabled!"
      }

    matchers:
      - type: word
        words:
          - "PowerShell Script Block Logging is disabled!"
# digest: 490a0046304402203c30c2aa07340f7d5e35163984d457bec4eb26b851cf2cd510b197e3f0e5319502204539dffe736fcae1987070c2b611de95eab53543255fb655e367af2caf42112c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_powershell-script-block-logging-disabled-powershell-script-block-logging-disabled.yaml`](../../pocs/2025/2025_powershell-script-block-logging-disabled-powershell-script-block-logging-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/powershell-script-block-logging-disabled.yaml
- https://www.elastic.co/guide/en/security/8.19/powershell-script-block-logging-disabled.html
- https://www.syxsense.com/securityarticles/windows_policies/syx-1016-11351.html
- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_logging_windows?view=powershell-7.6
- https://github.com/mgeeky/Penetration-Testing-Tools/blob/master/red-teaming/Disable-ScriptLogging.ps1
- https://www.splunk.com/en_us/blog/security/hunting-for-malicious-powershell-using-script-block-logging.html
- https://happycamper84.medium.com/enabling-powershell-scriptblock-and-transcript-logging-68a6ca339794
- https://detection.fyi/sigmahq/sigma/windows/registry/registry_set/registry_set_powershell_logging_disabled/
- https://www.tenable.com/audits/items/CIS_MS_Windows_10_Enterprise_Level_1_v1.5.0.audit:9015b0ad6579877bb9c90d52d7b49074
- https://calcomsoftware.com/ensure-turn-on-powershell-script-block-logging-is-set-to-disabled/
- https://seamlessintelligence.com.au/powershell_script_block_logging.html
