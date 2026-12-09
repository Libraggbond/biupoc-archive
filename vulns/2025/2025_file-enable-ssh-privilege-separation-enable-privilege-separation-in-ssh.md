---
title: 'file-enable-ssh-privilege-separation: Enable Privilege Separation in SSH'
cve: ''
severity: ''
type: ''
vendor: ''
product: file
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-enable-ssh-privilege-separation.yaml
biupoc_url: https://poc.biu.life/ti/ph7GQ9x5CTD0zEf2KhL0g32m4Ymh3JRI6sPLhkoi0Sbccx1z5MgnAjQUCrAPUjhbGU5UzkXfPE7w2wrsIDogS9VBjvgymDFeeWKyPw
references:
- https://github.com/projectdiscovery/nuclei-templates/pull/15366/files
- https://www.tenable.com/audits/items/CIS_AIX_7.1_Benchmark_v1.1.0_Level_1.audit:8f580c75158467bde2c42ab8436b4d84
- https://github.com/openssh/openssh-portable/blob/master/README.privsep
- https://security.stackexchange.com/questions/115896/can-someone-explain-how-sshd-does-privilege-separation
- https://support.logmein.com/remotelyanywhere/help/what-is-privilege-separation-in-ssh
- https://www.exploit-db.com/exploits/40962
- https://www.tenable.com/audits/items/CIS_Red_Hat_EL7_STIG_v2.0.0_STIG.audit:d756f3d116f51281b18730a398f66429
- https://github.com/ComplianceAsCode/content/issues/2158
---

# file-enable-ssh-privilege-separation: Enable Privilege Separation in SSH

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ph7GQ9x5CTD0zEf2KhL0g32m4Ymh3JRI6sPLhkoi0Sbccx1z5MgnAjQUCrAPUjhbGU5UzkXfPE7w2wrsIDogS9VBjvgymDFeeWKyPw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：file
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Privilege separation in SSH enhances security by running the SSH daemon with minimal privileges, reducing the risk of privilege escalation. It limits the impact of vulnerabilities, preventing full system compromise if SSH is exploited.

## PoC

```yaml
id: file-enable-ssh-privilege-separation

info:
  name: Enable Privilege Separation in SSH
  author: pussycat0x
  severity: unknown
  description: |
    Privilege separation in SSH enhances security by running the SSH daemon with minimal privileges, reducing the risk of privilege escalation. It limits the impact of vulnerabilities, preventing full system compromise if SSH is exploited.
  remediation: |
    Set UsePrivilegeSeparation yes in /etc/ssh/sshd_config to enhance security and restart the SSH service.
  reference:
    - https://vishalraj82.medium.com/hardening-openssh-security-37f5d634015f
    - https://www.stigviewer.com/stig/red_hat_enterprise_linux_9/2023-09-13/finding/V-258010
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
          - "UsePrivilegeSeparation yes"
        negative: true
# digest: 4a0a0047304502204138a392da7e1ca0ae7950b517d190c3578c7fdf8c122ba6e13854cc5bb07100022100904df0df0b65201e4173587731e1bd58ab68465ad4bac022d488c7e945cce4ab:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-enable-ssh-privilege-separation-enable-privilege-separation-in-ssh.yaml`](../../pocs/2025/2025_file-enable-ssh-privilege-separation-enable-privilege-separation-in-ssh.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-enable-ssh-privilege-separation.yaml
- https://github.com/projectdiscovery/nuclei-templates/pull/15366/files
- https://www.tenable.com/audits/items/CIS_AIX_7.1_Benchmark_v1.1.0_Level_1.audit:8f580c75158467bde2c42ab8436b4d84
- https://github.com/openssh/openssh-portable/blob/master/README.privsep
- https://security.stackexchange.com/questions/115896/can-someone-explain-how-sshd-does-privilege-separation
- https://support.logmein.com/remotelyanywhere/help/what-is-privilege-separation-in-ssh
- https://www.exploit-db.com/exploits/40962
- https://www.tenable.com/audits/items/CIS_Red_Hat_EL7_STIG_v2.0.0_STIG.audit:d756f3d116f51281b18730a398f66429
- https://github.com/ComplianceAsCode/content/issues/2158
