---
title: 'password-expiration: Ensure Password Expiration is Configured'
cve: ''
severity: 中危
type: ''
vendor: ''
product: password-expiration
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/password-expiration.yaml
biupoc_url: https://poc.biu.life/ti/MC2C_jIyzdaJWNZnafgW33I-p7qhFxxvm_hwaJn5qdRwA50AydZKfCBv65DOCxpoVoIVa6yRn3jGnygfWY6aebaF4QVZ8kw
references:
- https://www.tenable.com/audits/items/CIS_AlmaLinux_OS_9_v2.0.0_L1_Server.audit:3ea3118b828565a802844b1140f63bd1
- https://learn.microsoft.com/en-us/microsoft-365/admin/manage/set-password-expiration-policy?view=o365-worldwide
- https://www.tenable.com/audits/items/CIS_Amazon_Linux_2_v2.0.0_L1.audit:6a898f3c1e3072a6be354ee3b94aeb64
- https://secscan.acron.pl/centos7/5/4/1/1
- https://www.redhat.com/en/blog/password-expiration-date-linux
- https://kirkpatrickprice.com/blog/password-expiration-policy-and-best-practices/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
---

# password-expiration: Ensure Password Expiration is Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MC2C_jIyzdaJWNZnafgW33I-p7qhFxxvm_hwaJn5qdRwA50AydZKfCBv65DOCxpoVoIVa6yRn3jGnygfWY6aebaF4QVZ8kw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：password-expiration
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The PASS_MAX_DAYS setting in /etc/login.defs defines how long a password may be used before it must be changed.To comply with CIS Ubuntu Linux Benchmark, this value should be set to a number greater than 0 and less than or equal to 365.

## PoC

```yaml
id: password-expiration

info:
  name: Ensure Password Expiration is Configured
  author: Th3l0newolf
  severity: medium
  description: |
    The PASS_MAX_DAYS setting in /etc/login.defs defines how long a password may be used before it must be changed.To comply with CIS Ubuntu Linux Benchmark, this value should be set to a number greater than 0 and less than or equal to 365.
  remediation: |
    Edit /etc/login.defs and ensure the line is set to: PASS_MAX_DAYS 365 (or another value between 1 and 365).Verify the change with: grep -Pi -- '^\h*PASS_MAX_DAYS\h+\d+\b' /etc/login.defs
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
        MAX_DAYS_LINE=$(grep -Pi -- '^\h*PASS_MAX_DAYS\h+\d+\b' /etc/login.defs | head -n1)
        if [ -n "$MAX_DAYS_LINE" ]; then
          VALUE=$(echo "$MAX_DAYS_LINE" | awk '{print $2}')
          if [ "$VALUE" -gt 0 ] && [ "$VALUE" -le 365 ]; then
            echo "[password-expiration-check:Policy-Pass] [PASS_MAX_DAYS is $VALUE (valid)] [CIS_PASS]"
          else
            echo "[password-expiration-check:Policy-Fail] [PASS_MAX_DAYS is $VALUE (invalid)] [CIS_FAIL]"
          fi
        else
          echo "[password-expiration-check:Policy-Fail] [PASS_MAX_DAYS not set or malformed] [CIS_FAIL]"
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
# digest: 4a0a004730450221009cbba7657038b7d04af3978e24d438753c705b2be8c9303bb01944ae5b4e600602201d065b7a3fb76908156e03c53a22c3af9b2eaed544712284fa33520f6796396f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_password-expiration-ensure-password-expiration-is-configured.yaml`](../../pocs/2025/2025_password-expiration-ensure-password-expiration-is-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/password-expiration.yaml
- https://www.tenable.com/audits/items/CIS_AlmaLinux_OS_9_v2.0.0_L1_Server.audit:3ea3118b828565a802844b1140f63bd1
- https://learn.microsoft.com/en-us/microsoft-365/admin/manage/set-password-expiration-policy?view=o365-worldwide
- https://www.tenable.com/audits/items/CIS_Amazon_Linux_2_v2.0.0_L1.audit:6a898f3c1e3072a6be354ee3b94aeb64
- https://secscan.acron.pl/centos7/5/4/1/1
- https://www.redhat.com/en/blog/password-expiration-date-linux
- https://kirkpatrickprice.com/blog/password-expiration-policy-and-best-practices/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
