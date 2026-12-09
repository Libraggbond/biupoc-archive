---
title: 'rdp-drive-redirection-allowed: Remote Desktop Users Can Redirect Drives'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Remote Desktop
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/rdp-drive-redirection-allowed.yaml
biupoc_url: https://poc.biu.life/ti/3GZWDOAJyPqaF66YcAiTiqKxOuBASQ2zxqDd1Bhd7feKpDewfQedeU7kPfH9V5AV1ElO9GFx5sNNyruDcJFFlU_m1lV-C-VLcN0zwQFXIdUp-xiFkt27eA
references:
- https://learn.microsoft.com/en-us/azure/virtual-desktop/redirection-configure-drives-storage
- https://learn.microsoft.com/en-us/windows-365/enterprise/manage-rdp-device-redirections
- https://calcomsoftware.com/rds-do-not-allow-drive-redirection/
- https://www.prajwaldesai.com/disable-local-drive-redirection-using-gpo/
- https://www.reddit.com/r/cybersecurity/comments/1exnmnl/do_not_allow_drive_redirection_on_rdp/
- https://serverfault.com/questions/876424/only-allow-a-certain-drive-when-using-rds-drive-redirection
- https://www.tenable.com/audits/items/CIS_MS_SERVER_2019_Level_1_v1.3.0.audit:ad2888c62c242ad41e8b059282c49861
- https://remoteapphosting.com/billing/index.php/knowledgebase/4991/How-to-Enable-Drive-Redirection-for-Windows-Remote-Desktop.html
- https://www.net-usb.com/usb-over-rdp/remote-desktop-access-local-drive/
- https://docs.omnissa.com/bundle/Horizon-Remote-Desktop-FeaturesV2312/page/UseGroupPolicytoDeactivateClientDriveRedirection.html
---

# rdp-drive-redirection-allowed: Remote Desktop Users Can Redirect Drives

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3GZWDOAJyPqaF66YcAiTiqKxOuBASQ2zxqDd1Bhd7feKpDewfQedeU7kPfH9V5AV1ElO9GFx5sNNyruDcJFFlU_m1lV-C-VLcN0zwQFXIdUp-xiFkt27eA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Remote Desktop
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Remote Desktop users are allowed to redirect local drives, which can pose a security risk.

## PoC

```yaml
id: rdp-drive-redirection-allowed

info:
  name: Remote Desktop Users Can Redirect Drives
  author: princechaddha
  severity: medium
  description: Checks if Remote Desktop users are allowed to redirect local drives, which can pose a security risk.
  impact: |
    Allowing drive redirection during remote desktop sessions can expose sensitive files and data to remote users.
  remediation: |
    Disable drive redirection in Remote Desktop settings.
  tags: rdp,drive-redirection,code,windows-audit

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
      New-ItemProperty -Path 'HKLM:\Software\Policies\Microsoft\Windows NT\Terminal Services' -Name 'fDisableCdm' -Value 1 -PropertyType 'DWord'

    matchers:
      - type: word
        words:
          - "fDisableCdm  : 0"
# digest: 4a0a0047304502205b6c0e50927bee80df46e24439e164d908b8dccb47d000e75850f79a2d3c7ccb022100ed235a919429c305313255215299c1c252a259c3ace09468f2d871313e5397ff:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rdp-drive-redirection-allowed-remote-desktop-users-can-redirect-drives.yaml`](../../pocs/2025/2025_rdp-drive-redirection-allowed-remote-desktop-users-can-redirect-drives.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/rdp-drive-redirection-allowed.yaml
- https://learn.microsoft.com/en-us/azure/virtual-desktop/redirection-configure-drives-storage
- https://learn.microsoft.com/en-us/windows-365/enterprise/manage-rdp-device-redirections
- https://calcomsoftware.com/rds-do-not-allow-drive-redirection/
- https://www.prajwaldesai.com/disable-local-drive-redirection-using-gpo/
- https://www.reddit.com/r/cybersecurity/comments/1exnmnl/do_not_allow_drive_redirection_on_rdp/
- https://serverfault.com/questions/876424/only-allow-a-certain-drive-when-using-rds-drive-redirection
- https://www.tenable.com/audits/items/CIS_MS_SERVER_2019_Level_1_v1.3.0.audit:ad2888c62c242ad41e8b059282c49861
- https://remoteapphosting.com/billing/index.php/knowledgebase/4991/How-to-Enable-Drive-Redirection-for-Windows-Remote-Desktop.html
- https://www.net-usb.com/usb-over-rdp/remote-desktop-access-local-drive/
- https://docs.omnissa.com/bundle/Horizon-Remote-Desktop-FeaturesV2312/page/UseGroupPolicytoDeactivateClientDriveRedirection.html
