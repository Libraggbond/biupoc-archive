---
title: 'file-idle-timeout-interval: Set SSH Idle Timeout Interval'
cve: ''
severity: ''
type: ''
vendor: ''
product: file-idle-timeout-interval
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-idle-timeout-Interval.yaml
biupoc_url: https://poc.biu.life/ti/RdGBMACtg5dzB9v_4Pj28ORya2qBwczlKdZp7nPRpdfaEFTuqjY3TYHvNibfhs4zcPmYG8t_iKMV4uFg-tQ3ngCYAk-t
references:
- https://github.com/projectdiscovery/nuclei-templates/pull/15366/files
- https://www.tenable.com/audits/items/CIS_Red_Hat_EL7_v3.0.1_Server_L1.audit:d69a16dedc2c8b68537bd8c9839e8da4
- https://askubuntu.com/questions/1265201/set-ssh-idle-timeout-ubuntu-20-04
- https://oneuptime.com/blog/post/2026-03-04-ssh-idle-timeout-maxauthtries-rhel-9/view
- https://unix.stackexchange.com/questions/150402/what-is-the-default-idle-timeout-for-openssh
- https://help.strongdm.com/hc/en-us/articles/20854428921613-SSH-Idle-Connection-Timeout
- https://www.tenable.com/audits/items/CIS_AIX_7.1_Benchmark_v1.1.0_Level_1.audit:1cfb2cb7b7f21cfcb65b6e60b009b815
- https://sivapraveenr.medium.com/keeping-ssh-connections-alive-the-ultimate-guide-to-uninterrupted-connectivity-cda0d3857100
- https://support.hpe.com/hpesc/public/docDisplay?docId=c03023523&docLocale=en_US
- https://wafatech.sa/blog/linux/linux-security/configuring-secure-ssh-idle-timeout-on-linux-servers/
- https://bugzilla.redhat.com/show_bug.cgi?id=1873547
- https://bugzilla.redhat.com/show_bug.cgi?id=2038977
---

# file-idle-timeout-interval: Set SSH Idle Timeout Interval

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RdGBMACtg5dzB9v_4Pj28ORya2qBwczlKdZp7nPRpdfaEFTuqjY3TYHvNibfhs4zcPmYG8t_iKMV4uFg-tQ3ngCYAk-t) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：file-idle-timeout-interval
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Missing an SSH idle timeout interval can lead to security risks by allowing unattended sessions to remain open, increasing the chance of unauthorized access or session hijacking.

## PoC

```yaml
id: file-idle-timeout-interval

info:
  name: Set SSH Idle Timeout Interval
  author: pussycat0x
  severity: unknown
  description: |
    Missing an SSH idle timeout interval can lead to security risks by allowing unattended sessions to remain open, increasing the chance of unauthorized access or session hijacking.
  remediation: |
    Set ClientAliveInterval 300 and ClientAliveCountMax 0 in /etc/ssh/sshd_config to enforce an idle timeout and restart the SSH service.
  reference:
    - https://vishalraj82.medium.com/hardening-openssh-security-37f5d634015f
    - https://support.forcepoint.com/s/article/000015900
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
          - "ClientAliveInterval"
          - "ClientAliveCountMax"
        condition: or
        negative: true
# digest: 4a0a00473045022015133b4487142ff83a65980780210a8b78377c08d5939d117b528ec49b78f98b022100d2edb3ca543c655c9bd84f3888309b4a20c40557074dd405bcea1df996c843a2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-idle-timeout-interval-set-ssh-idle-timeout-interval.yaml`](../../pocs/2025/2025_file-idle-timeout-interval-set-ssh-idle-timeout-interval.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-idle-timeout-Interval.yaml
- https://github.com/projectdiscovery/nuclei-templates/pull/15366/files
- https://www.tenable.com/audits/items/CIS_Red_Hat_EL7_v3.0.1_Server_L1.audit:d69a16dedc2c8b68537bd8c9839e8da4
- https://askubuntu.com/questions/1265201/set-ssh-idle-timeout-ubuntu-20-04
- https://oneuptime.com/blog/post/2026-03-04-ssh-idle-timeout-maxauthtries-rhel-9/view
- https://unix.stackexchange.com/questions/150402/what-is-the-default-idle-timeout-for-openssh
- https://help.strongdm.com/hc/en-us/articles/20854428921613-SSH-Idle-Connection-Timeout
- https://www.tenable.com/audits/items/CIS_AIX_7.1_Benchmark_v1.1.0_Level_1.audit:1cfb2cb7b7f21cfcb65b6e60b009b815
- https://sivapraveenr.medium.com/keeping-ssh-connections-alive-the-ultimate-guide-to-uninterrupted-connectivity-cda0d3857100
- https://support.hpe.com/hpesc/public/docDisplay?docId=c03023523&docLocale=en_US
- https://wafatech.sa/blog/linux/linux-security/configuring-secure-ssh-idle-timeout-on-linux-servers/
- https://bugzilla.redhat.com/show_bug.cgi?id=1873547
- https://bugzilla.redhat.com/show_bug.cgi?id=2038977
