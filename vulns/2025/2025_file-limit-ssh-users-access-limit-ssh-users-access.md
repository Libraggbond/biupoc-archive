---
title: 'file-limit-ssh-users-access: Limit SSH Users Access'
cve: ''
severity: ''
type: ''
vendor: ''
product: file limit ssh users access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-limit-ssh-users-access.yaml
biupoc_url: https://poc.biu.life/ti/wrx1NvajigyAwfWYFyL_p9i6g8HDjE25sn7aZX6IZTJRBdnIlO0nHXTu9VmgD0xUHK-wuvAL-kbRPPh4id07IdK7bg
references:
- https://github.com/projectdiscovery/nuclei-templates/pull/15366/files
- https://nuclei-templates.com/vulnerability/dast/
- https://www.cyberciti.biz/tips/openssh-deny-or-restrict-access-to-users-and-groups.html
- https://dev.to/sebos/limiting-ssh-access-with-tcp-wrappers-allowusers-and-ip-restrictions-kco
- https://ostechnix.com/limit-the-number-of-ssh-logins-per-user-group-system/
- https://access.redhat.com/solutions/1402673
- https://www.oreilly.com/library/view/linux-security-cookbook/0596003919/ch03s14.html
- https://www.tenable.com/audits/items/CIS_Red_Hat_EL5_v2.2.1_L1.audit:ec90cfde4233c31b8e2adc7481efa206
---

# file-limit-ssh-users-access: Limit SSH Users Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wrx1NvajigyAwfWYFyL_p9i6g8HDjE25sn7aZX6IZTJRBdnIlO0nHXTu9VmgD0xUHK-wuvAL-kbRPPh4id07IdK7bg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：file limit ssh users access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Restricting SSH user access improves security by allowing only authorized users to connect, reducing the risk of unauthorized logins and potential attacks.

## PoC

```yaml
id: file-limit-ssh-users-access

info:
  name: Limit SSH Users Access
  author: pussycat0x
  severity: unknown
  description: |
    Restricting SSH user access improves security by allowing only authorized users to connect, reducing the risk of unauthorized logins and potential attacks.
  remediation: |
    Restrict SSH access by configuring AllowUsers or AllowGroups in /etc/ssh/sshd_config and restart the SSH service.
  reference:
    - https://vishalraj82.medium.com/hardening-openssh-security-37f5d634015f
    - https://cloud.ibm.com/docs/ssh-keys?topic=ssh-keys-granting-ssh-access-to-a-user
  metadata:
    verified: true
  tags: audit,config,file,ssh

file:
  - extensions:
      - all

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "# This is the sshd server system-wide configuration file"

      - type: word
        words:
          - "AllowUsers"
        negative: true
# digest: 4a0a00473045022100d4653c20bd62d6002b435d4eabe0d4c380a9995ffd37827139cd2f705abee49202205e31667183e2c8327613b0c8875101d12ee7827b5189f13ada6b246087fd81c8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-limit-ssh-users-access-limit-ssh-users-access.yaml`](../../pocs/2025/2025_file-limit-ssh-users-access-limit-ssh-users-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-limit-ssh-users-access.yaml
- https://github.com/projectdiscovery/nuclei-templates/pull/15366/files
- https://nuclei-templates.com/vulnerability/dast/
- https://www.cyberciti.biz/tips/openssh-deny-or-restrict-access-to-users-and-groups.html
- https://dev.to/sebos/limiting-ssh-access-with-tcp-wrappers-allowusers-and-ip-restrictions-kco
- https://ostechnix.com/limit-the-number-of-ssh-logins-per-user-group-system/
- https://access.redhat.com/solutions/1402673
- https://www.oreilly.com/library/view/linux-security-cookbook/0596003919/ch03s14.html
- https://www.tenable.com/audits/items/CIS_Red_Hat_EL5_v2.2.1_L1.audit:ec90cfde4233c31b8e2adc7481efa206
