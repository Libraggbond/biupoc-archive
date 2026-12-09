---
title: 'ssh-gssapiauthentication-disabled: sshd GSSAPIAuthentication - Disabled'
cve: ''
severity: 低危
type: ''
vendor: ''
product: sshd
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/ssh-gssapiauthentication-disabled.yaml
biupoc_url: https://poc.biu.life/ti/GtyZ7ZUSPAjSnPFU-APOnKJhtiCtdWVD8BTR2DYzxfKmdyMiL-HWRIpmLFprs-7nIDB5Onv85i0ss4XT-3gfEVTndw9Oe8wtfQYBxnkfIA
references:
- https://serverfault.com/questions/1129288/disabling-gssauthentication-in-sshd-conf-has-no-effect
- https://www.tenable.com/audits/items/CIS_Debian_Linux_13_v1.0.0_L2_Server.audit:326915531e5ce2f5b87de69e25346b32
- https://support.icompaas.com/support/solutions/articles/62000235497-ensure-sshd-gssapiauthentication-is-disabled
- https://access.redhat.com/solutions/6140692
- https://www.reddit.com/r/CentOSStream/comments/zs0jiq/ssh_providing_gssapi_even_though_its_disabled_in/
- https://coderwall.com/p/fukoew/speed-up-ssh-logon-by-disabling-gssapiauthentication
- https://access.redhat.com/discussions/6013291
- https://www.simplified.guide/ssh/enable-disable-gssapiauthentication
---

# ssh-gssapiauthentication-disabled: sshd GSSAPIAuthentication - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GtyZ7ZUSPAjSnPFU-APOnKJhtiCtdWVD8BTR2DYzxfKmdyMiL-HWRIpmLFprs-7nIDB5Onv85i0ss4XT-3gfEVTndw9Oe8wtfQYBxnkfIA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：sshd
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The GSSAPIAuthentication parameter in the SSH configuration file (sshd_config) controls whether GSSAPI-based user authentication is permitted. When enabled, it allows the use of Kerberos or other GSSAPI mechanisms for authenticating SSH connections.

## PoC

```yaml
id: ssh-gssapiauthentication-disabled

info:
  name: sshd GSSAPIAuthentication - Disabled
  author: Th3l0newolf
  severity: low
  description: |
    The GSSAPIAuthentication parameter in the SSH configuration file (sshd_config) controls whether GSSAPI-based user authentication is permitted. When enabled, it allows the use of Kerberos or other GSSAPI mechanisms for authenticating SSH connections.
  remediation:
    Disable GSSAPIAuthentication by editing /etc/ssh/sshd_config to set GSSAPIAuthentication no and restart SSH with sudo systemctl restart sshd.
  reference:
    - https://www.cisecurity.org/benchmark/ubuntu_linux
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
        # Use sudo for elevated access to parse the effective SSH configuration
        if ! command -v sshd &> /dev/null; then
          echo "[cis-ssh-gssapiauthentication-disabled:Policy-Error] [SSH daemon not found] [CIS_ERROR] [medium]"
          exit 1
        fi

        # Get the effective SSH configuration
        if ! gssapi_auth=$(sudo sshd -T 2>/dev/null | grep -i gssapiauthentication | awk '{print tolower($2)}' | tr -d ' \t'); then
          echo "[cis-ssh-gssapiauthentication-disabled:Policy-Error] [Failed to get SSH configuration] [CIS_ERROR] [medium]"
          exit 1
        fi

        # Check if the value is explicitly set to 'no'
        if [[ -n "$gssapi_auth" && "$gssapi_auth" == "no" ]]; then
          echo "[cis-ssh-gssapiauthentication-disabled:Policy-Pass] [GSSAPIAuthentication $gssapi_auth] [CIS_PASS] [medium]"
        else
          echo "[cis-ssh-gssapiauthentication-disabled:Policy-Fail] [GSSAPIAuthentication ${gssapi_auth:-unset}] [CIS_FAIL] [medium]"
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

      - type: word
        name: policy-error
        words:
          - "Policy-Error"
# digest: 490a0046304402203ea0832a8c4b917fb2679f7ad2ab9487115c54adfcff441be71dbb40d59da13a02201683771b631252e5015bae4fbebb7762c9b6af94da44c42224e548f8e0e4e3c8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ssh-gssapiauthentication-disabled-sshd-gssapiauthentication-disabled.yaml`](../../pocs/2025/2025_ssh-gssapiauthentication-disabled-sshd-gssapiauthentication-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/ssh-gssapiauthentication-disabled.yaml
- https://serverfault.com/questions/1129288/disabling-gssauthentication-in-sshd-conf-has-no-effect
- https://www.tenable.com/audits/items/CIS_Debian_Linux_13_v1.0.0_L2_Server.audit:326915531e5ce2f5b87de69e25346b32
- https://support.icompaas.com/support/solutions/articles/62000235497-ensure-sshd-gssapiauthentication-is-disabled
- https://access.redhat.com/solutions/6140692
- https://www.reddit.com/r/CentOSStream/comments/zs0jiq/ssh_providing_gssapi_even_though_its_disabled_in/
- https://coderwall.com/p/fukoew/speed-up-ssh-logon-by-disabling-gssapiauthentication
- https://access.redhat.com/discussions/6013291
- https://www.simplified.guide/ssh/enable-disable-gssapiauthentication
