---
title: 'get-stored-credentials-cmdkey: Get Stored Credentials - cmdkey'
cve: ''
severity: 高危
type: ''
vendor: ''
product: cmdkey
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/get-stored-credentials-cmdkey.yaml
biupoc_url: https://poc.biu.life/ti/BDjmF1cTpNjTh6CWTyQTPO0ME-Sk0-Aq1PbVtjH9_rbEH5a6rg-v2yRXhAGRXf1OSZnR8igpw5NJFF93SqQsODnZ66Jp
references:
- https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cmdkey
- https://stackoverflow.com/questions/28470945/retrieving-password-from-windows-credential-manager-using-cmd
- https://www.markwilson.co.uk/blog/2008/12/managing-stored-credentials-from-the-windows-command-prompt-using-cmdkey.htm
- https://www.grahamwatts.co.uk/windows-secrets/
- https://serverfault.com/questions/770996/where-does-credential-manager-store-credentials-on-the-file-system
- https://petri.com/shopping-for-credentials-with-cmdkey-exe/
- https://www.techtarget.com/searchenterprisedesktop/tip/Clear-cached-credentials-with-the-cmdkey-and-PowerShell
- https://systemweakness.com/windows-credential-manager-for-hackers-e67aad9c2a75
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.3
- https://www.shellspells.net/windows/system-ops/security/stored-credentials
---

# get-stored-credentials-cmdkey: Get Stored Credentials - cmdkey

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BDjmF1cTpNjTh6CWTyQTPO0ME-Sk0-Aq1PbVtjH9_rbEH5a6rg-v2yRXhAGRXf1OSZnR8igpw5NJFF93SqQsODnZ66Jp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：cmdkey
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The cmdkey /list command in Windows is used to list all the stored credentials on the system. These credentials can include saved usernames and passwords for network resources, websites, or remote computers.

## PoC

```yaml
id: get-stored-credentials-cmdkey

info:
  name: Get Stored Credentials - cmdkey
  author: pussycat0x
  severity: high
  description: |
    The cmdkey /list command in Windows is used to list all the stored credentials on the system. These credentials can include saved usernames and passwords for network resources, websites, or remote computers.
  metadata:
    verified: true
  tags: code,windows,privesc,ps,enum

self-contained: true

code:
  - engine:
      - powershell
      - powershell.exe

    args:
      - -ExecutionPolicy
      - Bypass
      - -File

    pattern: "*.ps1"

    source: |
      cmdkey /list

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a00473045022015e9929e942aa2e02815129c94477f42eb4a6c7632693abe6024f5f3116a63e3022100af0ba71a9a190d9f08f9764fdb777ed2a907b6592070f52b80ecbfb541b01f50:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_get-stored-credentials-cmdkey-get-stored-credentials-cmdkey.yaml`](../../pocs/2025/2025_get-stored-credentials-cmdkey-get-stored-credentials-cmdkey.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/get-stored-credentials-cmdkey.yaml
- https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cmdkey
- https://stackoverflow.com/questions/28470945/retrieving-password-from-windows-credential-manager-using-cmd
- https://www.markwilson.co.uk/blog/2008/12/managing-stored-credentials-from-the-windows-command-prompt-using-cmdkey.htm
- https://www.grahamwatts.co.uk/windows-secrets/
- https://serverfault.com/questions/770996/where-does-credential-manager-store-credentials-on-the-file-system
- https://petri.com/shopping-for-credentials-with-cmdkey-exe/
- https://www.techtarget.com/searchenterprisedesktop/tip/Clear-cached-credentials-with-the-cmdkey-and-PowerShell
- https://systemweakness.com/windows-credential-manager-for-hackers-e67aad9c2a75
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.3
- https://www.shellspells.net/windows/system-ops/security/stored-credentials
