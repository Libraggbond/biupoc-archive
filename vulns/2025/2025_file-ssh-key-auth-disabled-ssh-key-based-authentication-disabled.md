---
title: 'file-ssh-key-auth-disabled: SSH Key-Based Authentication - Disabled'
cve: ''
severity: ''
type: ''
vendor: ''
product: SSH Key Based Authentication
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-ssh-key-auth-required.yaml
biupoc_url: https://poc.biu.life/ti/iHaTXRSCXP3ie2GREQX_QLXCfWg0XoUVR7kLTRbAtAisxAj9XzZrqhXb_cAw8KiVkZngCyuHR_1ux-iq29HJMpr0_lgEIlal6oxOY5lWfp6P-mk
references:
- https://www.tenable.com/audits/items/CIS_Juniper_OS_v2.0.0_L2.audit:cd0b2afa7fa74c1fa1efe0f2fd186644
- https://nuclei-templates.com/vulnerability/dast/
- https://ploi.io/documentation/ssh/disable-public-key-authentication-in-ssh
- https://serverfault.com/questions/493213/temporarily-disable-ssh-public-key-authentication-from-client
- https://docs.rackspace.com/docs/enable-ssh-public-key-authentication
- https://www.ezeelogin.com/kb/article/12/enable-ssh-key-based-authentication-and-disable-password-authentication-in-ssh-302.html
- https://askubuntu.com/questions/1490961/how-to-force-ssh-keys-on-ubuntu-22-04-and-disable-password-authentication
- https://www.automox.com/worklets/disable-ssh-password-auth-linux
- https://devblogs.dewiride.com/blog/disable-password-authentication-and-use-ssh-keys-on-linux-ubuntu-server
- https://askubuntu.com/questions/346857/how-do-i-force-ssh-to-only-allow-users-with-a-key-to-log-in
---

# file-ssh-key-auth-disabled: SSH Key-Based Authentication - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iHaTXRSCXP3ie2GREQX_QLXCfWg0XoUVR7kLTRbAtAisxAj9XzZrqhXb_cAw8KiVkZngCyuHR_1ux-iq29HJMpr0_lgEIlal6oxOY5lWfp6P-mk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：SSH Key Based Authentication
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SSH key-based authentication is disabled, allowing password-based logins, which increases the risk of brute-force attacks and unauthorized access.

## PoC

```yaml
id: file-ssh-key-auth-disabled

info:
  name: SSH Key-Based Authentication - Disabled
  author: pussycat0x
  severity: unknown
  description: |
    SSH key-based authentication is disabled, allowing password-based logins, which increases the risk of brute-force attacks and unauthorized access.
  remediation: |
    Enable SSH key-based authentication by adding the public key to ~/.ssh/authorized_keys and disabling password authentication in /etc/ssh/sshd_config (PasswordAuthentication no).
  reference:
    - https://vishalraj82.medium.com/hardening-openssh-security-37f5d634015f
    - https://www.digitalocean.com/community/tutorials/how-to-configure-ssh-key-based-authentication-on-a-linux-server
  metadata:
    verified: true
  tags: audit,config,file,ssh

file:
  - extensions:
      - all

    matchers:
      - type: word
        words:
          - "PasswordAuthentication yes"
# digest: 4a0a00473045022100b43f27c7d5657e32da83477f0570e82071941a304b3e85cd5bf69f363b018e6d02206f4ea207f22e9a085e59213202084b3e5b5d71ad5283e34bf28da0cd9a3ca8f6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-ssh-key-auth-disabled-ssh-key-based-authentication-disabled.yaml`](../../pocs/2025/2025_file-ssh-key-auth-disabled-ssh-key-based-authentication-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-ssh-key-auth-required.yaml
- https://www.tenable.com/audits/items/CIS_Juniper_OS_v2.0.0_L2.audit:cd0b2afa7fa74c1fa1efe0f2fd186644
- https://nuclei-templates.com/vulnerability/dast/
- https://ploi.io/documentation/ssh/disable-public-key-authentication-in-ssh
- https://serverfault.com/questions/493213/temporarily-disable-ssh-public-key-authentication-from-client
- https://docs.rackspace.com/docs/enable-ssh-public-key-authentication
- https://www.ezeelogin.com/kb/article/12/enable-ssh-key-based-authentication-and-disable-password-authentication-in-ssh-302.html
- https://askubuntu.com/questions/1490961/how-to-force-ssh-keys-on-ubuntu-22-04-and-disable-password-authentication
- https://www.automox.com/worklets/disable-ssh-password-auth-linux
- https://devblogs.dewiride.com/blog/disable-password-authentication-and-use-ssh-keys-on-linux-ubuntu-server
- https://askubuntu.com/questions/346857/how-do-i-force-ssh-to-only-allow-users-with-a-key-to-log-in
