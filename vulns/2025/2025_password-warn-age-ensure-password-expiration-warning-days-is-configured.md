---
title: 'password-warn-age: Ensure Password Expiration Warning Days is Configured'
cve: ''
severity: 中危
type: ''
vendor: ''
product: password-warn
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/password-warn-age.yaml
biupoc_url: https://poc.biu.life/ti/oWS0c1qggmS_DD0251t3XA9FJ0BtWeJvnf8w4iJTFEoH6TuMAytWgm9j_8wMu46Dy_8P_Kx_BGQ4j7l-0MBnXI6gLE7rWhxlZ9yVX3NZc0VHqCYW5Xvt6ZU
references:
- https://www.tenable.com/audits/items/CIS_Rocky_Linux_9_v2.0.0_L1_Server.audit:a157a428ba9f4087d58605e2be87ff96
- https://forum.bigfix.com/t/ensure-password-expiration-warning-days-is-5-or-more/28195
- https://www.tenable.com/audits/items/CIS_Ubuntu_16.04_LTS_Server_v1.1.0_L1.audit:a8722718b46b1c7c78cdf0804bce2b67
- https://www.redhat.com/en/blog/password-expiration-date-linux
- https://www.tenable.com/audits/items/CIS_Amazon_Linux_2_v3.0.0_L1.audit:273df41112cbb4ac3c1510467276c6d5
- https://www.tenable.com/audits/items/CIS_Red_Hat_EL8_Server_v2.0.0_L1.audit:a845f825b838b9c2a8285649ec498dd1
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://github.com/dev-sec/cis-dil-benchmark/blob/master/controls/5_4_user_accounts_and_environments.rb
- https://www.cisecurity.org/insights/white-papers/cis-password-policy-guide
---

# password-warn-age: Ensure Password Expiration Warning Days is Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oWS0c1qggmS_DD0251t3XA9FJ0BtWeJvnf8w4iJTFEoH6TuMAytWgm9j_8wMu46Dy_8P_Kx_BGQ4j7l-0MBnXI6gLE7rWhxlZ9yVX3NZc0VHqCYW5Xvt6ZU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：password-warn
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The PASS_WARN_AGE setting in /etc/login.defs defines the number of days before password expiration that users are warned.To comply with CIS Ubuntu Linux Benchmark, this value should be set to 7 to provide sufficient notice for users to change passwords.

## PoC

```yaml
id: password-warn-age

info:
  name: Ensure Password Expiration Warning Days is Configured
  author: Th3l0newolf
  severity: medium
  description: |
    The PASS_WARN_AGE setting in /etc/login.defs defines the number of days before password expiration that users are warned.To comply with CIS Ubuntu Linux Benchmark, this value should be set to 7 to provide sufficient notice for users to change passwords.
  remediation: |
    Edit /etc/login.defs and ensure the line is set to: PASS_WARN_AGE 7.Verify the change with: grep -Pi -- '^\h*PASS_WARN_AGE\h+\d+\b' /etc/login.defs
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
        WARN_AGE_LINE=$(grep -Pi -- '^\h*PASS_WARN_AGE\h+\d+\b' /etc/login.defs | head -n1)
        if [ -n "$WARN_AGE_LINE" ]; then
          VALUE=$(echo "$WARN_AGE_LINE" | awk '{print $2}')
          if [ "$VALUE" -eq 7 ]; then
            echo "[password-warn-age-check:Policy-Pass] [PASS_WARN_AGE is $VALUE (valid)] [CIS_PASS]"
          else
            echo "[password-warn-age-check:Policy-Fail] [PASS_WARN_AGE is $VALUE (invalid)] [CIS_FAIL]"
          fi
        else
          echo "[password-warn-age-check:Policy-Fail] [PASS_WARN_AGE not set or malformed] [CIS_FAIL]"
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
# digest: 4a0a00473045022015f03c2bbecc12ef5fd92faa8928633477ade84d8fcd8980daad1984cba9ce56022100bc5d09e37c69098da51ad12d5fe668c86785f76d2b1e1b19515f3018a73f9e8a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_password-warn-age-ensure-password-expiration-warning-days-is-configured.yaml`](../../pocs/2025/2025_password-warn-age-ensure-password-expiration-warning-days-is-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/password-warn-age.yaml
- https://www.tenable.com/audits/items/CIS_Rocky_Linux_9_v2.0.0_L1_Server.audit:a157a428ba9f4087d58605e2be87ff96
- https://forum.bigfix.com/t/ensure-password-expiration-warning-days-is-5-or-more/28195
- https://www.tenable.com/audits/items/CIS_Ubuntu_16.04_LTS_Server_v1.1.0_L1.audit:a8722718b46b1c7c78cdf0804bce2b67
- https://www.redhat.com/en/blog/password-expiration-date-linux
- https://www.tenable.com/audits/items/CIS_Amazon_Linux_2_v3.0.0_L1.audit:273df41112cbb4ac3c1510467276c6d5
- https://www.tenable.com/audits/items/CIS_Red_Hat_EL8_Server_v2.0.0_L1.audit:a845f825b838b9c2a8285649ec498dd1
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://github.com/dev-sec/cis-dil-benchmark/blob/master/controls/5_4_user_accounts_and_environments.rb
- https://www.cisecurity.org/insights/white-papers/cis-password-policy-guide
