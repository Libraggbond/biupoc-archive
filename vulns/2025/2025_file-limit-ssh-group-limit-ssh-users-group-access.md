---
title: 'file-limit-ssh-group: Limit SSH Users Group Access'
cve: ''
severity: ''
type: ''
vendor: ''
product: file-limit-ssh-group
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-limit-ssh-group.yaml
biupoc_url: https://poc.biu.life/ti/gwF782k0tECUWJZPouHPZGb3TEtycVInKRaRO-DS5y_fBTrXqXV-uIa95JwnsDAGS-cr3HrknRzNHSExBvcblWSiZLY-
references:
- https://oneuptime.com/blog/post/2026-03-02-restrict-ssh-access-specific-users-groups-ubuntu/view
- https://ostechnix.com/allow-deny-ssh-access-particular-user-group-linux/
- https://www.cyberciti.biz/tips/openssh-deny-or-restrict-access-to-users-and-groups.html
- https://oneuptime.com/blog/post/2026-03-04-limit-ssh-access-allowusers-allowgroups-rhel-9/view
- https://access.redhat.com/solutions/3893151
- https://dev.to/sebos/limiting-ssh-access-with-tcp-wrappers-allowusers-and-ip-restrictions-kco
- https://www.ipserverone.info/knowledge-base/restrict-ssh-login-by-user-or-group-using-sshd_config/
- https://my.cloudfanatic.net/knowledgebase/60/Limit-SSH-Logins-Per-UserorGrouporSystem.html
- https://serverfault.com/questions/109768/sshd-restriction-per-user-basis
- https://www.reddit.com/r/redhat/comments/1degce7/how_to_restrict_ssh_access_to_users_part_of_wheel/
---

# file-limit-ssh-group: Limit SSH Users Group Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gwF782k0tECUWJZPouHPZGb3TEtycVInKRaRO-DS5y_fBTrXqXV-uIa95JwnsDAGS-cr3HrknRzNHSExBvcblWSiZLY-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：file-limit-ssh-group
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Limiting SSH user group access enhances security by restricting login permissions to authorized groups, reducing the attack surface and preventing unauthorized access.

## PoC

```yaml
id: file-limit-ssh-group

info:
  name: Limit SSH Users Group Access
  author: pussycat0x
  severity: unknown
  description: |
    Limiting SSH user group access enhances security by restricting login permissions to authorized groups, reducing the attack surface and preventing unauthorized access.
  remediation: |
    Ensure only necessary users are listed in AllowUsers within /etc/ssh/sshd_config, then restart the SSH service.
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
          - "AllowGroups"
        negative: true
# digest: 490a0046304402201bf46836cc1c9c0d678530c5166f58c9e6d2be6bde12ee9df19c3f611ecacd7f022011099d6e8891b6948a096831ef5eab2e747b1fe16de30f10dd8d50fc27c0ea37:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-limit-ssh-group-limit-ssh-users-group-access.yaml`](../../pocs/2025/2025_file-limit-ssh-group-limit-ssh-users-group-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-limit-ssh-group.yaml
- https://oneuptime.com/blog/post/2026-03-02-restrict-ssh-access-specific-users-groups-ubuntu/view
- https://ostechnix.com/allow-deny-ssh-access-particular-user-group-linux/
- https://www.cyberciti.biz/tips/openssh-deny-or-restrict-access-to-users-and-groups.html
- https://oneuptime.com/blog/post/2026-03-04-limit-ssh-access-allowusers-allowgroups-rhel-9/view
- https://access.redhat.com/solutions/3893151
- https://dev.to/sebos/limiting-ssh-access-with-tcp-wrappers-allowusers-and-ip-restrictions-kco
- https://www.ipserverone.info/knowledge-base/restrict-ssh-login-by-user-or-group-using-sshd_config/
- https://my.cloudfanatic.net/knowledgebase/60/Limit-SSH-Logins-Per-UserorGrouporSystem.html
- https://serverfault.com/questions/109768/sshd-restriction-per-user-basis
- https://www.reddit.com/r/redhat/comments/1degce7/how_to_restrict_ssh_access_to_users_part_of_wheel/
