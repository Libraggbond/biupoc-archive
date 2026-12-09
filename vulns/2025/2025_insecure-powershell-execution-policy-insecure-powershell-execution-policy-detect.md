---
title: 'insecure-powershell-execution-policy: Insecure PowerShell Execution Policy - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: insecure powershell execution policy
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/insecure-powershell-execution-policy.yaml
biupoc_url: https://poc.biu.life/ti/io5nh7Gl7xO_Z3tJJBAxZjpPcdcqHGB9NrGyPqoRMmV7o5qA47BZqMA9DZwAHanVhGIToQGy1FmJr-AX1fSgTfXMOOSBpfHgaiJdmQDn-JnfyimM8F0
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://detection.fyi/sigmahq/sigma/windows/process_creation/proc_creation_win_powershell_set_policies_to_unsecure_level/
- https://projectdiscovery.io/blog/windows-security-hardening-and-auditing-nuclei-templates-v10-1-0
---

# insecure-powershell-execution-policy: Insecure PowerShell Execution Policy - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/io5nh7Gl7xO_Z3tJJBAxZjpPcdcqHGB9NrGyPqoRMmV7o5qA47BZqMA9DZwAHanVhGIToQGy1FmJr-AX1fSgTfXMOOSBpfHgaiJdmQDn-JnfyimM8F0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：insecure powershell execution policy
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the PowerShell Execution Policy is set to an insecure level, which could allow unauthorized or malicious scripts to run.

## PoC

```yaml
id: insecure-powershell-execution-policy

info:
  name: Insecure PowerShell Execution Policy - Detect
  author: JeonSungHyun[nukunga]
  severity: medium
  description: |
    Checks if the PowerShell Execution Policy is set to an insecure level, which could allow unauthorized or malicious scripts to run.
  reference:
    - https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies?view=powershell-7.4
  impact: |
    An insecure Execution Policy can allow unauthorized or malicious scripts to execute, increasing the risk of security breaches and system compromise.
  remediation: |
    Set execution policy to RemoteSigned or AllSigned according to your organization's policy.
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
      $policies = Get-ExecutionPolicy -List
      foreach ($p in $policies) {
        if ($p.ExecutionPolicy -in @("Bypass", "Unrestricted")) {
           Write-Output "Insecure Execution Policy found: $($p.Scope) - $($p.ExecutionPolicy)"
        }
      }

    matchers:
      - type: word
        words:
          - "Insecure Execution Policy found:"
# digest: 4a0a004730450221008fc37ffd4676b7f406377886be57f1aa1a51e479a6969e5d20f129b64dfb054702202a8697b3243081a38234d9430515af89f69ccca7690c469dd4d52aaafc6db813:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_insecure-powershell-execution-policy-insecure-powershell-execution-policy-detect.yaml`](../../pocs/2025/2025_insecure-powershell-execution-policy-insecure-powershell-execution-policy-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/insecure-powershell-execution-policy.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://detection.fyi/sigmahq/sigma/windows/process_creation/proc_creation_win_powershell_set_policies_to_unsecure_level/
- https://projectdiscovery.io/blog/windows-security-hardening-and-auditing-nuclei-templates-v10-1-0
