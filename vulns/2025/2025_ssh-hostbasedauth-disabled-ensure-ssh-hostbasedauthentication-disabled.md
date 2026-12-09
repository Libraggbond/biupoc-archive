---
title: 'ssh-hostbasedauth-disabled: Ensure SSH HostbasedAuthentication - Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ssh
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/ssh-hostbasedauth-disabled.yaml
biupoc_url: https://poc.biu.life/ti/VJ01Pt03EgpxpHdCdwL0iahV7uJyvdNxkcMmhmpC2aQQ-aQw4xeydoVsypgKFiyh3BoJoI_yn0RgPKyb7R8lIwk7BAX5FODnCuiCWN9l4ZGN_huHdQ
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.3
- https://www.tenable.com/audits/items/CIS_Debian_Linux_11_v1.0.0_L1_Server.audit:904614069f3b3f8489d756bd69d5b658
- https://secscan.acron.pl/centos7/5/2/7
- https://www.tenable.com/audits/items/CIS_Ubuntu_20.04_LTS_v1.1.0_Workstation_L1.audit:2fbde0b6df801167b9219386d9891e3e
- https://support.icompaas.com/support/solutions/articles/62000235499-ensure-sshd-hostbasedauthentication-is-disabled
- https://docs.datadoghq.com/security/default_rules/def-000-fqw/
- https://cve.imfht.com/poc_detail/76a24a3ba0678fbb10784d8a7c03ea2e31be521d
---

# ssh-hostbasedauth-disabled: Ensure SSH HostbasedAuthentication - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VJ01Pt03EgpxpHdCdwL0iahV7uJyvdNxkcMmhmpC2aQQ-aQw4xeydoVsypgKFiyh3BoJoI_yn0RgPKyb7R8lIwk7BAX5FODnCuiCWN9l4ZGN_huHdQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ssh
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The HostbasedAuthentication parameter determines whether SSH authentication is permitted using trusted hosts, based on entries in .rhosts or /etc/hosts.equiv, in combination with successful public key authentication from the client host.

## PoC

```yaml
id: ssh-hostbasedauth-disabled

info:
  name: Ensure SSH HostbasedAuthentication - Disabled
  author: Th3l0newolf
  severity: high
  description: |
    The HostbasedAuthentication parameter determines whether SSH authentication is permitted using trusted hosts, based on entries in .rhosts or /etc/hosts.equiv, in combination with successful public key authentication from the client host.
  remediation: |
    Edit /etc/ssh/sshd_config to set 'HostbasedAuthentication no' and restart SSH service with 'sudo systemctl restart sshd'.
  reference:
    - https://www.cisecurity.org/benchmark/ubuntu_linux
    - https://docs.datadoghq.com/security/default_rules/def-000-fqw/
  metadata:
    verified: true
  tags: cis,local,ssh,linux,audit,ubuntu,benchmark

self-contained: true

code:
  - engine:
      - bash

    args:
      - "-c"
      - |
        SSHD_CONFIG="/etc/ssh/sshd_config"
        # Check if the parameter is set to yes (bad)
        if grep -i '^\s*HostbasedAuthentication\s\+yes' "$SSHD_CONFIG" >/dev/null; then
          current_value=$(grep -i '^\s*HostbasedAuthentication' "$SSHD_CONFIG" | head -1 | tr -d '\n')
          echo "[cis-ssh-hostbasedauth-disabled:Policy-Fail] [$current_value] [CIS_FAIL] [medium]"
        else
          echo "[cis-ssh-hostbasedauth-disabled:Policy-Pass] [HostbasedAuthentication no or not set] [CIS_PASS] [medium]"
        fi

    matchers:
      - type: word
        name: policy-pass
        words:
          - "Policy-Pass"

      - type: word
        name: policy-fail
        words:
          - "Policy-Fail"
# digest: 490a004630440220143cf5a634bf8bfdd48a2dd1285e72edce7ba02474d4c4eb3e848c2f1790093102207c2cf4247a5fe9536dde6756ef936b79aeb786b9c7311dd0461daf36f54ea233:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ssh-hostbasedauth-disabled-ensure-ssh-hostbasedauthentication-disabled.yaml`](../../pocs/2025/2025_ssh-hostbasedauth-disabled-ensure-ssh-hostbasedauthentication-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/ssh-hostbasedauth-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.3
- https://www.tenable.com/audits/items/CIS_Debian_Linux_11_v1.0.0_L1_Server.audit:904614069f3b3f8489d756bd69d5b658
- https://secscan.acron.pl/centos7/5/2/7
- https://www.tenable.com/audits/items/CIS_Ubuntu_20.04_LTS_v1.1.0_Workstation_L1.audit:2fbde0b6df801167b9219386d9891e3e
- https://support.icompaas.com/support/solutions/articles/62000235499-ensure-sshd-hostbasedauthentication-is-disabled
- https://docs.datadoghq.com/security/default_rules/def-000-fqw/
- https://cve.imfht.com/poc_detail/76a24a3ba0678fbb10784d8a7c03ea2e31be521d
