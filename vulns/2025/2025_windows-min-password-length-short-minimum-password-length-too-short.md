---
title: 'windows-min-password-length-short: Minimum Password Length Too Short'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: windows
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-min-password-length-short.yaml
biupoc_url: https://poc.biu.life/ti/bl54q9Zkcs1XEGzHyoe3fRVMRmWZKdTpG5BHWVF6pR7eGJnFP0nySaKviXY1bzzkpVPJWCaNjOW_A1gq60jdrvVI1NGtzKhowOExJKp5gvK9
references:
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/minimum-password-length
- https://www.sikich.com/insight/how-to-enforce-long-passwords-with-over-14-characters-in-windows/
- https://support.microsoft.com/en-us/topic/minimum-password-length-auditing-and-enforcement-on-certain-versions-of-windows-5ef7fecf-3325-f56b-cc10-4fd565aacc59
- https://www.blackhillsinfosec.com/increase-minimum-character-password-length-15-policies-active-directory/
- https://4sysops.com/archives/minimum-password-length-default-domain-policy-versus-set-addefaultdomainpasswordpolicy/
- https://www.bomzan.com/2022/11/01/windows-password-gpo-increase-minimum-password-length-to-15-or-more-characters/
- https://serverfault.com/questions/703171/enforce-15-character-minimum-password-length-on-windows
- https://docs.liongard.com/docs/apps-and-services-system-inspector-summary
- https://learn.microsoft.com/en-us/answers/questions/2185180/windows-server-2019-not-allowing-minimum-password
---

# windows-min-password-length-short: Minimum Password Length Too Short

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bl54q9Zkcs1XEGzHyoe3fRVMRmWZKdTpG5BHWVF6pR7eGJnFP0nySaKviXY1bzzkpVPJWCaNjOW_A1gq60jdrvVI1NGtzKhowOExJKp5gvK9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：windows
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the minimum password length for local accounts is set to less than 8 characters.

## PoC

```yaml
id: windows-min-password-length-short

info:
  name: Minimum Password Length Too Short
  author: princechaddha
  severity: high
  description: Checks if the minimum password length for local accounts is set to less than 8 characters.
  impact: |
    Short passwords are easier to crack, compromising system security.
  remediation: |
    Set the minimum password length to at least 8 characters for local accounts.
  tags: windows,code,windows-audit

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
      $policy = Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters' -Name 'MinimumPasswordLength' -ErrorAction SilentlyContinue;
      if ($policy -and $policy.MinimumPasswordLength -lt 8) {
        Write-Output 'Minimum password length is too short';
      }

    matchers:
      - type: word
        part: body
        words:
          - "Minimum password length is too short"
# digest: 4a0a0047304502204e6bdfeaa63c2f82aecf403219c418ccc031cf895041ebca8f70497036d68223022100a77590df5011a21be573db6fb0ad405e8e7ec0e0ae3cac5ed5403380841d4b53:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-min-password-length-short-minimum-password-length-too-short.yaml`](../../pocs/2025/2025_windows-min-password-length-short-minimum-password-length-too-short.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-min-password-length-short.yaml
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/minimum-password-length
- https://www.sikich.com/insight/how-to-enforce-long-passwords-with-over-14-characters-in-windows/
- https://support.microsoft.com/en-us/topic/minimum-password-length-auditing-and-enforcement-on-certain-versions-of-windows-5ef7fecf-3325-f56b-cc10-4fd565aacc59
- https://www.blackhillsinfosec.com/increase-minimum-character-password-length-15-policies-active-directory/
- https://4sysops.com/archives/minimum-password-length-default-domain-policy-versus-set-addefaultdomainpasswordpolicy/
- https://www.bomzan.com/2022/11/01/windows-password-gpo-increase-minimum-password-length-to-15-or-more-characters/
- https://serverfault.com/questions/703171/enforce-15-character-minimum-password-length-on-windows
- https://docs.liongard.com/docs/apps-and-services-system-inspector-summary
- https://learn.microsoft.com/en-us/answers/questions/2185180/windows-server-2019-not-allowing-minimum-password
