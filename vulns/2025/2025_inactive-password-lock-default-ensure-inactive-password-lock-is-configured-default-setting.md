---
title: 'inactive-password-lock-default: Ensure Inactive Password Lock is Configured (Default Setting)'
cve: ''
severity: 高危
type: ''
vendor: ''
product: inactive password lock
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/inactive-password-lock-default.yaml
biupoc_url: https://poc.biu.life/ti/ITvuouODOjKnqWjPBeZ0O8KkgvMNMT7iBs7PsfB6J7NKYHfXlBQc0CCWz1L-PEAG_VOObjzfyXJ5makCoS5m52VifXiAOmOh6QnEC8h8T3sK_AeoLO82CDLstiePugXQGzAP6Qk
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/audit/cis/ubuntu/inactive-password-lock-default.yaml
- https://cve.imfht.com/poc_detail/3efc88158ec03b89a5f2ce59deb00f84dffa98d8
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://www.tenable.com/audits/items/CIS_Distribution_Independent_Linux_Server_L1_v1.1.0.audit:5e4c8657973271c8ec3fc7b1ba46cae5
- https://support.icompaas.com/support/solutions/articles/62000235472-ensure-inactive-password-lock-is-30-days-or-less
- https://secscan.acron.pl/centos7/5/4/1/4
- https://www.tenable.com/audits/items/CIS_Red_Hat_EL7_STIG_v2.0.0_STIG.audit:fc0bbed23876b5e87f6fc9a50407b140
- https://documentation.ubuntu.com/aws/aws-how-to/instances/cis-hardening/
- https://itsecure.hu/wp-content/uploads/2025/05/CIS_Debian_Linux_12_Benchmark_v1.1.0.pdf
---

# inactive-password-lock-default: Ensure Inactive Password Lock is Configured (Default Setting)

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ITvuouODOjKnqWjPBeZ0O8KkgvMNMT7iBs7PsfB6J7NKYHfXlBQc0CCWz1L-PEAG_VOObjzfyXJ5makCoS5m52VifXiAOmOh6QnEC8h8T3sK_AeoLO82CDLstiePugXQGzAP6Qk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：inactive password lock
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

This policy ensures the default user inactivity lock is configured properly.User accounts that remain inactive for more than 45 days after password expiration should be disabled.

## PoC

```yaml
id: inactive-password-lock-default

info:
  name: Ensure Inactive Password Lock is Configured (Default Setting)
  author: Th3l0newolf
  severity: high
  description: |
    This policy ensures the default user inactivity lock is configured properly.User accounts that remain inactive for more than 45 days after password expiration should be disabled.
  remediation: |
    Ensure the default INACTIVE parameter is set to 45 days for new accounts.To configure, run: sudo useradd -D -f 45
  reference:
    - https://www.cisecurity.org/benchmark/ubuntu_linux
  metadata:
    verified: true
  tags: cis,local,cisecurity,audit,linux,ubuntu,password

self-contained: true

code:
  - engine:
      - bash
    args:
      - "-c"
      - |
        INACTIVE_DAYS=$(useradd -D | grep -i INACTIVE | awk -F= '{print $2}')
        if [ -z "$INACTIVE_DAYS" ] || [ "$INACTIVE_DAYS" -gt 45 ]; then
          echo "[inactive-password-lock-default-check:Policy-Fail] [INACTIVE=$INACTIVE_DAYS (invalid)] [CIS_FAIL]"
        else
          echo "[inactive-password-lock-default-check:Policy-Pass] [INACTIVE=$INACTIVE_DAYS (valid)] [CIS_PASS]"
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
# digest: 4b0a00483046022100f3e5e3bb36176a8550312176a50c0d7938dd4f2f85ef28d7d5e7c24be37656d1022100cde95da0edd31265b7ef7145e309d7e5768146ab14079dd84f6d75e9b111041e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_inactive-password-lock-default-ensure-inactive-password-lock-is-configured-default-setting.yaml`](../../pocs/2025/2025_inactive-password-lock-default-ensure-inactive-password-lock-is-configured-default-setting.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/inactive-password-lock-default.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/audit/cis/ubuntu/inactive-password-lock-default.yaml
- https://cve.imfht.com/poc_detail/3efc88158ec03b89a5f2ce59deb00f84dffa98d8
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://www.tenable.com/audits/items/CIS_Distribution_Independent_Linux_Server_L1_v1.1.0.audit:5e4c8657973271c8ec3fc7b1ba46cae5
- https://support.icompaas.com/support/solutions/articles/62000235472-ensure-inactive-password-lock-is-30-days-or-less
- https://secscan.acron.pl/centos7/5/4/1/4
- https://www.tenable.com/audits/items/CIS_Red_Hat_EL7_STIG_v2.0.0_STIG.audit:fc0bbed23876b5e87f6fc9a50407b140
- https://documentation.ubuntu.com/aws/aws-how-to/instances/cis-hardening/
- https://itsecure.hu/wp-content/uploads/2025/05/CIS_Debian_Linux_12_Benchmark_v1.1.0.pdf
