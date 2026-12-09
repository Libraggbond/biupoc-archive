---
title: 'linux-automountd-enabled: Automountd Service Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: linux-automountd-enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-automountd-enabled.yaml
biupoc_url: https://poc.biu.life/ti/TJR0TIO7JQ_vuQ89M1yP7ib1j7braOSAYNOKoSI3NLJPzdbXTrLGbtcLU_766hbWu3rPPRl1TZuypnj16Ge3NQ
references:
- https://unix.stackexchange.com/questions/570958/mount-vs-automount-systemd-units-which-one-to-use-for-what
- https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/8/html/managing_file_systems/mounting-file-systems-on-demand_managing-file-systems
- https://www.freedesktop.org/software/systemd/man/systemd.automount.html
- https://man7.org/linux/man-pages/man8/automount.8.html
- https://anteru.net/blog/2019/automatic-mounts-using-systemd/
- https://dohost.us/index.php/2025/10/27/managing-mount-points-and-devices-with-systemd-mount-and-automount-units-mount-automount/
- https://askubuntu.com/questions/1329032/automount-with-autofs-setup-but-not-working
- https://www.redhat.com/en/blog/mount-nfs-filesystems-autofs
- https://forum.manjaro.org/t/automount-systemd-unit-needs-a-restart-to-work-on-every-boot/104456
- https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/7/html/linux_domain_identity_authentication_and_policy_guide/configuring-automount
- https://oneuptime.com/blog/post/2026-03-02-how-to-configure-systemd-automount-units-on-ubuntu/view
---

# linux-automountd-enabled: Automountd Service Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TJR0TIO7JQ_vuQ89M1yP7ib1j7braOSAYNOKoSI3NLJPzdbXTrLGbtcLU_766hbWu3rPPRl1TZuypnj16Ge3NQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：linux-automountd-enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The automountd service, when enabled or running, allowed a local attacker to execute arbitrary commands with root privileges by exploiting automatic mount options. This misconfiguration led to local privilege escalation.

## PoC

```yaml
id: linux-automountd-enabled

info:
  name: Automountd Service Enabled
  author: songyaeji
  severity: medium
  description: |
    The automountd service, when enabled or running, allowed a local attacker to execute arbitrary commands with root privileges by exploiting automatic mount options. This misconfiguration led to local privilege escalation.
  reference:
    - https://isms.kisa.or.kr
  metadata:
    verified: true
  tags: local,linux,privesc,kisa

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      whoami

  - engine:
      - sh
      - bash
    source: |
      if pgrep -x "automountd" > /dev/null; then
        echo "[VULNERABLE] automountd service is running"
      else
        echo "[SAFE] automountd service is not running"
      fi

    matchers-condition: and
    matchers:
      - type: word
        part: response
        words:
          - "root"
        negative: true

      - type: word
        part: response
        words:
          - "[VULNERABLE]"
# digest: 4a0a0047304502203bae281737c0bf4a782527ac4b1f087046778d156478e8942e0f62bc57de275602210080d389c9fdfcdb96b3290985fcbba51ad85076327ed6aabd5af318ba4dc0f0e2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_linux-automountd-enabled-automountd-service-enabled.yaml`](../../pocs/2025/2025_linux-automountd-enabled-automountd-service-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-automountd-enabled.yaml
- https://unix.stackexchange.com/questions/570958/mount-vs-automount-systemd-units-which-one-to-use-for-what
- https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/8/html/managing_file_systems/mounting-file-systems-on-demand_managing-file-systems
- https://www.freedesktop.org/software/systemd/man/systemd.automount.html
- https://man7.org/linux/man-pages/man8/automount.8.html
- https://anteru.net/blog/2019/automatic-mounts-using-systemd/
- https://dohost.us/index.php/2025/10/27/managing-mount-points-and-devices-with-systemd-mount-and-automount-units-mount-automount/
- https://askubuntu.com/questions/1329032/automount-with-autofs-setup-but-not-working
- https://www.redhat.com/en/blog/mount-nfs-filesystems-autofs
- https://forum.manjaro.org/t/automount-systemd-unit-needs-a-restart-to-work-on-every-boot/104456
- https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/7/html/linux_domain_identity_authentication_and_policy_guide/configuring-automount
- https://oneuptime.com/blog/post/2026-03-02-how-to-configure-systemd-automount-units-on-ubuntu/view
