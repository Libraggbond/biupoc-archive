---
title: 'password-min-days: Ensure Minimum Password Days is Configured'
cve: ''
severity: 中危
type: ''
vendor: ''
product: password-min-days
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/password-min-days.yaml
biupoc_url: https://poc.biu.life/ti/8YtwTcFhkLnbSdafeu6SQhUDLjW3WeIOxnYwaCKDMrsX4oMZQa0e8N2SONW-jH8lr5r6Sbgd7TG7NrEZdF43waYGGOU2GHL2epL2dBGk
references:
- https://www.tenable.com/audits/items/CIS_Ubuntu_Linux_20.04_LTS_v3.0.0_L2_Server.audit:1f424a3096fc2d9e0038bb3d27c78276
- https://www.tenable.com/audits/items/CIS_Amazon_Linux_2_v2.0.0_L1.audit:eafba5ef6dbb5468c8845148264dbabf
- https://www.manageengine.com/vulnerability-management/misconfiguration/linux-password-policies/minimum-password-age-in-linux.html
- https://www.redhat.com/en/blog/password-expiration-date-linux
- https://www.tenable.com/audits/items/CIS_Ubuntu_16.04_LTS_Server_v2.0.0_L1.audit:fe5ca5dab91dbcd820d3d69d98696e53
- https://www.cyberciti.biz/tips/linux-set-default-password-expiry-for-all-new-users.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://www.networkworld.com/article/968498/viewing-and-configuring-password-aging-on-linux.html
---

# password-min-days: Ensure Minimum Password Days is Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8YtwTcFhkLnbSdafeu6SQhUDLjW3WeIOxnYwaCKDMrsX4oMZQa0e8N2SONW-jH8lr5r6Sbgd7TG7NrEZdF43waYGGOU2GHL2epL2dBGk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：password-min-days
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The PASS_MIN_DAYS setting in /etc/login.defs defines the minimum number of days required between password changes.This prevents users from rapidly cycling through passwords to bypass password history requirements.

## PoC

```yaml
id: password-min-days

info:
  name: Ensure Minimum Password Days is Configured
  author: Th3l0newolf
  severity: medium
  description: |
    The PASS_MIN_DAYS setting in /etc/login.defs defines the minimum number of days required between password changes.This prevents users from rapidly cycling through passwords to bypass password history requirements.
  remediation: |
    Edit /etc/login.defs and ensure the line is set to: PASS_MIN_DAYS 1 (or another value greater than 0).Verify the change with: grep -Pi -- '^\h*PASS_MIN_DAYS\h+\d+\b' /etc/login.defs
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
        MIN_DAYS_LINE=$(grep -Pi -- '^\h*PASS_MIN_DAYS\h+\d+\b' /etc/login.defs | head -n1)
        if [ -n "$MIN_DAYS_LINE" ]; then
          VALUE=$(echo "$MIN_DAYS_LINE" | awk '{print $2}')
          if [ "$VALUE" -gt 0 ]; then
            echo "[password-min-days-check:Policy-Pass] [PASS_MIN_DAYS is $VALUE (valid)] [CIS_PASS]"
          else
            echo "[password-min-days-check:Policy-Fail] [PASS_MIN_DAYS is $VALUE (invalid)] [CIS_FAIL]"
          fi
        else
          echo "[password-min-days-check:Policy-Fail] [PASS_MIN_DAYS not set or malformed] [CIS_FAIL]"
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
# digest: 4a0a004730450220330c91b891028088a62cf87539435efb09e867da81d82656fe153f2032b450c8022100f5c059a68d37d56fbb607417af39f2cdad76a318f41d466fb1d89e57edf1d05c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_password-min-days-ensure-minimum-password-days-is-configured.yaml`](../../pocs/2025/2025_password-min-days-ensure-minimum-password-days-is-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/password-min-days.yaml
- https://www.tenable.com/audits/items/CIS_Ubuntu_Linux_20.04_LTS_v3.0.0_L2_Server.audit:1f424a3096fc2d9e0038bb3d27c78276
- https://www.tenable.com/audits/items/CIS_Amazon_Linux_2_v2.0.0_L1.audit:eafba5ef6dbb5468c8845148264dbabf
- https://www.manageengine.com/vulnerability-management/misconfiguration/linux-password-policies/minimum-password-age-in-linux.html
- https://www.redhat.com/en/blog/password-expiration-date-linux
- https://www.tenable.com/audits/items/CIS_Ubuntu_16.04_LTS_Server_v2.0.0_L1.audit:fe5ca5dab91dbcd820d3d69d98696e53
- https://www.cyberciti.biz/tips/linux-set-default-password-expiry-for-all-new-users.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://www.networkworld.com/article/968498/viewing-and-configuring-password-aging-on-linux.html
