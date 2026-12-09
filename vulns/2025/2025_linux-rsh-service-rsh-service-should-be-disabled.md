---
title: 'linux-rsh-service: rsh Service Should Be Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: linux-rsh-service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-rsh-service.yaml
biupoc_url: https://poc.biu.life/ti/thK2tkR86kJ_A4sBxufo5ZB_X8TXQqWv7R5XyoGcsg4swkCZahVj2zbjGcYVHGbunQCDrr819C0w5-XIMQYQGl4j_A
references:
- https://unix.stackexchange.com/questions/61033/what-is-rsh-and-how-to-disable-it
- https://www.manageengine.com/vulnerability-management/misconfiguration/linux-insecure-services/how-to-disable-remote-shell-in-linux.html
- https://community.hpe.com/t5/operating-system-hp-ux/disabling-rsh/td-p/5087824
- https://askubuntu.com/questions/550029/disable-rsh-on-ubuntu-server
- https://www.ibm.com/support/pages/ibm-aix-how-disable-rsh-and-rlogin-services
- https://www.tenable.com/audits/items/CIS_Aliyun_Linux_2_L1_v1.0.0.audit:0541fc17d098e6b8091e8c1d31b4d004
- https://www.ssh.com/academy/ssh/rsh
- https://learn.microsoft.com/en-us/azure/governance/policy/samples/guest-configuration-baseline-linux
- https://www.fortra.com/resources/vulnerabilities/rsh-detection
- https://itsupport.umd.edu/itsupport/?id=kb_article_view&sysparm_article=KB0010053
---

# linux-rsh-service: rsh Service Should Be Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/thK2tkR86kJ_A4sBxufo5ZB_X8TXQqWv7R5XyoGcsg4swkCZahVj2zbjGcYVHGbunQCDrr819C0w5-XIMQYQGl4j_A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：linux-rsh-service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Assessed the operational status of the rsh service on the system.Running rsh could have allowed unauthorized users to gain access or extract sensitive information, representing a significant security risk.

## PoC

```yaml
id: linux-rsh-service

info:
  name: rsh Service Should Be Disabled
  author: songyaeji
  severity: high
  description: |
   Assessed the operational status of the rsh service on the system.Running rsh could have allowed unauthorized users to gain access or extract sensitive information, representing a significant security risk.
  reference:
    - https://isms.kisa.or.kr
  tags: linux,local,audit,kisa,compliance

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      if grep -i 'disable[[:space:]]*=[[:space:]]*no' /etc/xinetd.d/rsh 2>/dev/null; then
          echo "[VULNERABLE] rsh service is enabled"
      else
          echo "[SAFE] rsh service is disabled"
      fi

    matchers:
      - type: word
        part: response
        words:
          - "[VULNERABLE]"
# digest: 490a00463044022033b38de938931e97c6dae4db07a43ccf5b914fdc77d09467f50ed7f9fe8e027e0220453f6d5a24c1e28bfaab7ac33a33aa2ab1de8c671b76ac3a76df3d8efe0e7ab7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_linux-rsh-service-rsh-service-should-be-disabled.yaml`](../../pocs/2025/2025_linux-rsh-service-rsh-service-should-be-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-rsh-service.yaml
- https://unix.stackexchange.com/questions/61033/what-is-rsh-and-how-to-disable-it
- https://www.manageengine.com/vulnerability-management/misconfiguration/linux-insecure-services/how-to-disable-remote-shell-in-linux.html
- https://community.hpe.com/t5/operating-system-hp-ux/disabling-rsh/td-p/5087824
- https://askubuntu.com/questions/550029/disable-rsh-on-ubuntu-server
- https://www.ibm.com/support/pages/ibm-aix-how-disable-rsh-and-rlogin-services
- https://www.tenable.com/audits/items/CIS_Aliyun_Linux_2_L1_v1.0.0.audit:0541fc17d098e6b8091e8c1d31b4d004
- https://www.ssh.com/academy/ssh/rsh
- https://learn.microsoft.com/en-us/azure/governance/policy/samples/guest-configuration-baseline-linux
- https://www.fortra.com/resources/vulnerabilities/rsh-detection
- https://itsupport.umd.edu/itsupport/?id=kb_article_view&sysparm_article=KB0010053
