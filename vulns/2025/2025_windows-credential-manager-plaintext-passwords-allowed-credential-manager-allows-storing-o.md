---
title: 'windows-credential-manager-plaintext-passwords-allowed: Credential Manager Allows Storing of Plain Text Passwords'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Windows Credential Manager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-credential-manager-plaintext-passwords-allowed.yaml
biupoc_url: https://poc.biu.life/ti/IBOrSxl-CrVrZCdB9DicNqZrwcSV64HfZimBRpU9zBND_iEhOTe2SZ0asL6m_jbGua9zuB2lLJjSyaCCyxUptH2yY0YlU0k16w8vJQw0L9HRMOWicLGxXbTW9lKON9fpcK9sgNn_h9jno2-YJNqa
references:
- https://security.stackexchange.com/questions/119765/how-secure-is-the-windows-credential-manager
- https://o365reports.com/store-passwords-in-windows-credential-manager-to-avoid-powershell-prompts/
- https://toastit.dev/2018/07/09/safe-credentials/
- https://www.thehacker.recipes/ad/movement/credentials/dumping/windows-credential-manager
- https://horizon-secured.com/2026/02/20/harvesting-plaintext-passwords-in-windows-os/
- https://woshub.com/saved-passwords-windows-credential-manager/
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/network-access-do-not-allow-storage-of-passwords-and-credentials-for-network-authentication
- https://attack.mitre.org/techniques/T1555/004/
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/microsoft/Git-Credential-Manager-for-Windows/issues/854
---

# windows-credential-manager-plaintext-passwords-allowed: Credential Manager Allows Storing of Plain Text Passwords

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IBOrSxl-CrVrZCdB9DicNqZrwcSV64HfZimBRpU9zBND_iEhOTe2SZ0asL6m_jbGua9zuB2lLJjSyaCCyxUptH2yY0YlU0k16w8vJQw0L9HRMOWicLGxXbTW9lKON9fpcK9sgNn_h9jno2-YJNqa) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Windows Credential Manager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the system allows storage of plain text passwords in Credential Manager.

## PoC

```yaml
id: windows-credential-manager-plaintext-passwords-allowed

info:
  name: Credential Manager Allows Storing of Plain Text Passwords
  author: princechaddha
  severity: high
  description: Checks if the system allows storage of plain text passwords in Credential Manager.
  impact: |
    Storing plain text passwords can lead to credential theft if the system is compromised.
  remediation: |
    Configure Credential Manager to prevent the storage of plain text passwords.
  tags: windows,credentials,password,code,windows-audit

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
      if ((Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\SecurityProviders\WDigest' -Name 'UseLogonCredential' -ErrorAction SilentlyContinue).UseLogonCredential -eq 1)
        {
          Write-Output 'Credential Manager stores plain text passwords';
        }

    matchers:
      - type: word
        words:
          - "Credential Manager stores plain text passwords"
# digest: 490a0046304402201cdd6dcb1d4af45e017aa70b4db6f6949439c37960033d79f387b27088a46ce802205c5ef37b8d701f727d849cc66f822000f121e93f72c0aa99b77fe7a84c406297:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-credential-manager-plaintext-passwords-allowed-credential-manager-allows-storing-o.yaml`](../../pocs/2025/2025_windows-credential-manager-plaintext-passwords-allowed-credential-manager-allows-storing-o.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-credential-manager-plaintext-passwords-allowed.yaml
- https://security.stackexchange.com/questions/119765/how-secure-is-the-windows-credential-manager
- https://o365reports.com/store-passwords-in-windows-credential-manager-to-avoid-powershell-prompts/
- https://toastit.dev/2018/07/09/safe-credentials/
- https://www.thehacker.recipes/ad/movement/credentials/dumping/windows-credential-manager
- https://horizon-secured.com/2026/02/20/harvesting-plaintext-passwords-in-windows-os/
- https://woshub.com/saved-passwords-windows-credential-manager/
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/network-access-do-not-allow-storage-of-passwords-and-credentials-for-network-authentication
- https://attack.mitre.org/techniques/T1555/004/
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/microsoft/Git-Credential-Manager-for-Windows/issues/854
