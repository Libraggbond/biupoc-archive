---
title: 'hard-disk-default-share: Hard Disk Default Share Removal Check'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Hard Disk Default Share
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/hard-disk-default-share.yaml
biupoc_url: https://poc.biu.life/ti/hgQ-ZtQq4nS6pwr1f4BmiTw24_teUDRrlwQ0lYeaZdpTn5cTKM6fHqIdcSfXBp-Qv4AUhnNAHqXcbOfBLh44bYBiVNqQLnfVd0CcTOQ
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://cve.imfht.com/poc_detail/9babae7350a1cd643bc222efca911d404b509e26?lang=en
- https://cve.imfht.com/poc_detail/9babae7350a1cd643bc222efca911d404b509e26
- https://www.oreilly.com/library/view/network-security-hacks/0596006438/ch02s08.html
- https://sysprobs.com/disable-administrative-shares-windows-7-lets-data-secret
- https://superuser.com/questions/1347778/how-to-stop-sharing-for-drives-that-marks-as-default-share-in-windows-7
- https://www.techrepublic.com/forums/discussions/admin-and-default-drive-shares-removed/
---

# hard-disk-default-share: Hard Disk Default Share Removal Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hgQ-ZtQq4nS6pwr1f4BmiTw24_teUDRrlwQ0lYeaZdpTn5cTKM6fHqIdcSfXBp-Qv4AUhnNAHqXcbOfBLh44bYBiVNqQLnfVd0CcTOQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Hard Disk Default Share
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure default administrative shares (e.g., C$, D$, Admin$) are disabled by verifying that the AutoShareServer registry value is set to 0.Leaving these shares enabled can expose system resources to unauthorized access.

## PoC

```yaml
id: hard-disk-default-share

info:
  name: Hard Disk Default Share Removal Check
  author: nukunga[SungHyunJeon]
  severity: medium
  description: |
    Ensure default administrative shares (e.g., C$, D$, Admin$) are disabled by verifying that the AutoShareServer registry value is set to 0.
    Leaving these shares enabled can expose system resources to unauthorized access.
  impact: |
   If the AutoShareServer registry value is set to 1 or default administrative shares (excluding IPC$) are present, attackers may exploit them to gain unauthorized access to system resources.
  remediation: |
    Permanently disable default administrative shares by setting the AutoShareServer registry value to 0 at:
    - HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\lanmanserver\parameters
    - Additionally, remove any non-essential default shares using the appropriate system management tools.
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/?boardId=bbs_0000000000000004&mode=view&cntId=85
  tags: ftp,iis,code,windows-audit,kisa,share-permissions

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
      $vulnerable = $false
      # Check the AutoShareServer registry value
      $regPath = 'HKLM:\SYSTEM\CurrentControlSet\Services\lanmanserver\parameters'
      $autoShare = (Get-ItemProperty -Path $regPath -Name AutoShareServer -ErrorAction SilentlyContinue).AutoShareServer
      if ($autoShare -eq 1) {
          $vulnerable = $true
      }
      # Retrieve list of shared folders using 'net share'
      $netShares = net share | Out-String
      $lines = $netShares -split "`n"
      $shareNames = @()
      $startParsing = $false
      foreach ($line in $lines) {
          if ($line -match "^-+") {
              $startParsing = $true
              continue
          }
          if ($startParsing -and $line.Trim() -ne "" -and $line -notmatch "The command completed successfully") {
              $tokens = $line.Trim() -split "\s+"
              if ($tokens.Count -gt 0) {
                  $shareNames += $tokens[0]
              }
          }
      }
      # Define default shares to check (excluding IPC$)
      $defaultShares = @("C$", "D$", "Admin$")
      foreach ($share in $shareNames) {
          if ($defaultShares -contains $share) {
              $vulnerable = $true
              break
          }
      }
      if ($vulnerable) {
          "DEFAULT_SHARE_VULNERABLE"
      } else {
          "DEFAULT_SHARE_COMPLIANT"
      }

    matchers:
      - type: word
        words:
          - "DEFAULT_SHARE_VULNERABLE"
# digest: 4a0a004730450221009ebdc7c1aef05392bad7dfec19455d19a49841b9c5450289066663f12f7cf7b702205fc2205ef3699f0479d05c18f6ba580269db8bfb3265cd700a7084fbe01794e2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_hard-disk-default-share-hard-disk-default-share-removal-check.yaml`](../../pocs/2025/2025_hard-disk-default-share-hard-disk-default-share-removal-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/hard-disk-default-share.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://cve.imfht.com/poc_detail/9babae7350a1cd643bc222efca911d404b509e26?lang=en
- https://cve.imfht.com/poc_detail/9babae7350a1cd643bc222efca911d404b509e26
- https://www.oreilly.com/library/view/network-security-hacks/0596006438/ch02s08.html
- https://sysprobs.com/disable-administrative-shares-windows-7-lets-data-secret
- https://superuser.com/questions/1347778/how-to-stop-sharing-for-drives-that-marks-as-default-share-in-windows-7
- https://www.techrepublic.com/forums/discussions/admin-and-default-drive-shares-removed/
