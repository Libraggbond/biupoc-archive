---
title: 'file-disable-ssh-forwarding: Disable SSH Forwarding'
cve: ''
severity: ''
type: ''
vendor: ''
product: file disable ssh forwarding
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-disable-ssh-forwarding.yaml
biupoc_url: https://poc.biu.life/ti/W8b0-mdTj7QZC_QMCHQ7DqGTlPwo0BSgTgZDaLX4Z2IQjyEBpaj-7p5shKk-W6YMkgtQi3Cy0fDhYbbweqw
references:
- https://www.ibm.com/docs/en/pcmc/4.2.1?topic=settings-disable-ssh-forwarding
- https://stackoverflow.com/questions/44335815/how-to-disable-ssh-agent-forwarding
- https://superuser.com/questions/229743/howto-disable-ssh-local-port-forwarding
- https://docs.ssh.com/manuals/server-zos-admin/55/Disabling_Agent_Forwarding.html
- https://www.tenable.com/audits/items/CIS_Debian_Linux_11_v2.0.0_L2_Server.audit:85cd3ce2718bf412a903862ddfdf0fa0
- https://news.ycombinator.com/item?id=40227624
- https://medium.com/@bornaly/why-i-always-disable-ssh-agent-forwarding-on-linux-and-how-attackers-steal-your-keys-through-it-52c52573fa2f
- https://www.manageengine.com/vulnerability-management/misconfiguration/linux-secure-shell/disable-ssh-port-forwarding.html
- https://support.icompaas.com/support/solutions/articles/62000235470-ensure-sshd-disableforwarding-is-enabled
- https://blog.tinned-software.net/restrict-ssh-access-to-port-forwarding-to-one-specific-port/
---

# file-disable-ssh-forwarding: Disable SSH Forwarding

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W8b0-mdTj7QZC_QMCHQ7DqGTlPwo0BSgTgZDaLX4Z2IQjyEBpaj-7p5shKk-W6YMkgtQi3Cy0fDhYbbweqw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：file disable ssh forwarding
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SSH forwarding can enhance security by encrypting traffic (X11, agent, or port forwarding), but it also poses risks if misused. Attackers with access to a compromised system can pivot to other machines, potentially escalating privileges or stealing credentials.

## PoC

```yaml
id: file-disable-ssh-forwarding

info:
  name: Disable SSH Forwarding
  author: pussycat0x
  severity: unknown
  description: |
    SSH forwarding can enhance security by encrypting traffic (X11, agent, or port forwarding), but it also poses risks if misused. Attackers with access to a compromised system can pivot to other machines, potentially escalating privileges or stealing credentials.
  remediation: |
    Set X11Forwarding no and AllowTcpForwarding no in /etc/ssh/sshd_config to disable SSH forwarding and restart the SSH service.
  reference:
    - https://vishalraj82.medium.com/hardening-openssh-security-37f5d634015f
  metadata:
    verified: true
  tags: audit,config,file,ssh

file:
  - extensions:
      - all

    matchers:
      - type: word
        words:
          - "AllowTcpForwarding yes"
          - "X11Forwarding yes"
        condition: or
# digest: 4a0a00473045022100b5d591ec36d5a157ed75093a528e2f566c9369fed97e6634d5f2432384feb55d022050d1fee27508ea7f4caf0a2778435d0a27bcab9707d5abfd8c9eb2f13de77c8c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-disable-ssh-forwarding-disable-ssh-forwarding.yaml`](../../pocs/2025/2025_file-disable-ssh-forwarding-disable-ssh-forwarding.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-disable-ssh-forwarding.yaml
- https://www.ibm.com/docs/en/pcmc/4.2.1?topic=settings-disable-ssh-forwarding
- https://stackoverflow.com/questions/44335815/how-to-disable-ssh-agent-forwarding
- https://superuser.com/questions/229743/howto-disable-ssh-local-port-forwarding
- https://docs.ssh.com/manuals/server-zos-admin/55/Disabling_Agent_Forwarding.html
- https://www.tenable.com/audits/items/CIS_Debian_Linux_11_v2.0.0_L2_Server.audit:85cd3ce2718bf412a903862ddfdf0fa0
- https://news.ycombinator.com/item?id=40227624
- https://medium.com/@bornaly/why-i-always-disable-ssh-agent-forwarding-on-linux-and-how-attackers-steal-your-keys-through-it-52c52573fa2f
- https://www.manageengine.com/vulnerability-management/misconfiguration/linux-secure-shell/disable-ssh-port-forwarding.html
- https://support.icompaas.com/support/solutions/articles/62000235470-ensure-sshd-disableforwarding-is-enabled
- https://blog.tinned-software.net/restrict-ssh-access-to-port-forwarding-to-one-specific-port/
