---
title: 'file-disable-root-login: Disable SSH Root Login'
cve: ''
severity: ''
type: ''
vendor: ''
product: file
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-disable-root-login.yaml
biupoc_url: https://poc.biu.life/ti/izRLY269pz7kKHOcVC8k2N7EsLo6G9o90ERVDD-DdLaHqza-BCWTqYhpep3Vg9psw-ODyMRt_xRBA7h_xXk
references:
- https://github.com/projectdiscovery/nuclei-templates/pull/15366/files
- https://askubuntu.com/questions/27559/how-do-i-disable-remote-ssh-login-as-root-from-a-server
- https://www.veerotech.net/kb/how-to-disable-ssh-login-for-root-user/
- https://access.redhat.com/solutions/6974675
- https://www.tenable.com/audits/items/CIS_Red_Hat_EL5_v2.2.1_L1.audit:275a54e27163084d951e989a2868ddd3
- https://forums.rockylinux.org/t/disallow-ssh-root-login/6464
- https://medium.com/@PhoenixIgnitedTech/disabling-root-access-via-ssh-on-a-linux-server-657683d4be51
- https://www.ibm.com/docs/en/db2/12.1.x?topic=installation-enable-disable-remote-root-login
---

# file-disable-root-login: Disable SSH Root Login

> 数据来源：[BiuPoC](https://poc.biu.life/ti/izRLY269pz7kKHOcVC8k2N7EsLo6G9o90ERVDD-DdLaHqza-BCWTqYhpep3Vg9psw-ODyMRt_xRBA7h_xXk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：file
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Disabling direct root login can help prevent unauthorized users from gaining full control over your system.

## PoC

```yaml
id: file-disable-root-login

info:
  name: Disable SSH Root Login
  author: pussycat0x
  severity: unknown
  description: |
    Disabling direct root login can help prevent unauthorized users from gaining full control over your system.
  remediation: |
    Set PermitRootLogin no in /etc/ssh/sshd_config to disable root login and restart the SSH service.
  reference:
    - https://vishalraj82.medium.com/hardening-openssh-security-37f5d634015f
    - https://www.tecmint.com/disable-or-enable-ssh-root-login-and-limit-ssh-access-in-linux/
  metadata:
    verified: true
  tags: audit,config,file,ssh

file:
  - extensions:
      - all

    matchers:
      - type: word
        words:
          - "PermitRootLogin yes"
# digest: 4b0a0048304602210095f832f934bcf5d2aa65398bb50cc4d2f81d335f8c2522a05b0922f906e24f39022100e10c5047a0952c1df8f5ce6b985ad5db5454c674cf35cc9e32156c4beebce5b6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-disable-root-login-disable-ssh-root-login.yaml`](../../pocs/2025/2025_file-disable-root-login-disable-ssh-root-login.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-disable-root-login.yaml
- https://github.com/projectdiscovery/nuclei-templates/pull/15366/files
- https://askubuntu.com/questions/27559/how-do-i-disable-remote-ssh-login-as-root-from-a-server
- https://www.veerotech.net/kb/how-to-disable-ssh-login-for-root-user/
- https://access.redhat.com/solutions/6974675
- https://www.tenable.com/audits/items/CIS_Red_Hat_EL5_v2.2.1_L1.audit:275a54e27163084d951e989a2868ddd3
- https://forums.rockylinux.org/t/disallow-ssh-root-login/6464
- https://medium.com/@PhoenixIgnitedTech/disabling-root-access-via-ssh-on-a-linux-server-657683d4be51
- https://www.ibm.com/docs/en/db2/12.1.x?topic=installation-enable-disable-remote-root-login
