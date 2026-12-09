---
title: 'strong-password-hashing: Ensure Strong Password Hashing Algorithm is Configured'
cve: ''
severity: 高危
type: ''
vendor: ''
product: strong password hashing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/strong-password-hashing.yaml
biupoc_url: https://poc.biu.life/ti/Z0ZfrrpMj7mmII3hY6sk0jrYcCBtmbn0RDC7OiykNtBNEoPV7OH8utdrDDFyFum7o6n0nsjcFtJvWfupAnt0FXLQsJKWFpfJVG_3EzzjsoSA8ct-PuQGstQ
references:
- https://www.tenable.com/audits/items/CIS_Rocky_Linux_9_v2.0.0_L1_Server.audit:2d609941c2b24fb79693911316f3355b
- https://support.icompaas.com/support/solutions/articles/62000235467-ensure-strong-password-hashing-algorithm-is-configured
- https://secscan.acron.pl/centos7/5/3/4
- https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
- https://www.tenable.com/audits/items/CIS_CentOS_8_Server_v2.0.0_L1.audit:b7df167cea5928db5f6d8c986b62af54
- https://www.tenable.com/audits/items/CIS_Ubuntu_16.04_LTS_Server_v1.1.0_L1.audit:17a10459d68558c4ca8d0c80fe94c813
- https://bellatorcyber.com/blog/best-password-hashing-algorithms-of-2023
- https://auth0.com/blog/hashing-passwords-one-way-road-to-security/
- https://experienceleague.adobe.com/en/docs/commerce-operations/configuration-guide/security/password-hashing
- https://github.com/MVladislav/ansible-cis-ubuntu-2204/blob/main/README.md
---

# strong-password-hashing: Ensure Strong Password Hashing Algorithm is Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z0ZfrrpMj7mmII3hY6sk0jrYcCBtmbn0RDC7OiykNtBNEoPV7OH8utdrDDFyFum7o6n0nsjcFtJvWfupAnt0FXLQsJKWFpfJVG_3EzzjsoSA8ct-PuQGstQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：strong password hashing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The ENCRYPT_METHOD setting in /etc/login.defs specifies the algorithm used to hash passwords.It should be set to SHA512 or yescrypt, as weaker algorithms may expose passwords to brute-force attacks.

## PoC

```yaml
id: strong-password-hashing

info:
  name: Ensure Strong Password Hashing Algorithm is Configured
  author: Th3l0newolf
  severity: high
  description: |
    The ENCRYPT_METHOD setting in /etc/login.defs specifies the algorithm used to hash passwords.It should be set to SHA512 or yescrypt, as weaker algorithms may expose passwords to brute-force attacks.
  remediation: |
    Edit /etc/login.defs and set ENCRYPT_METHOD to either SHA512 or yescrypt.Verify with: grep -Pi -- '^\h*ENCRYPT_METHOD\h+(SHA512|yescrypt)\b' /etc/login.defs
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
        HASH_METHOD_LINE=$(grep -Pi -- '^\h*ENCRYPT_METHOD\h+(SHA512|yescrypt)\b' /etc/login.defs | head -n1)
        if [ -n "$HASH_METHOD_LINE" ]; then
          VALUE=$(echo "$HASH_METHOD_LINE" | awk '{print $2}' | tr '[:upper:]' '[:lower:]')
          if [ "$VALUE" = "sha512" ] || [ "$VALUE" = "yescrypt" ]; then
            echo "[strong-password-hashing-check:Policy-Pass] [ENCRYPT_METHOD is $VALUE (valid)] [CIS_PASS]"
          else
            echo "[strong-password-hashing-check:Policy-Fail] [ENCRYPT_METHOD is $VALUE (invalid)] [CIS_FAIL]"
          fi
        else
          echo "[strong-password-hashing-check:Policy-Fail] [ENCRYPT_METHOD not set or malformed] [CIS_FAIL]"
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
# digest: 4a0a00473045022100cd6bf4ce19f4fb0e8d029237a76e2574dd9d82278c7a528d5f633f2f6201bc29022053f3b756734482a237fa8af52147eb59164c143c06d425727c1ddb5b4ad4340c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_strong-password-hashing-ensure-strong-password-hashing-algorithm-is-configured.yaml`](../../pocs/2025/2025_strong-password-hashing-ensure-strong-password-hashing-algorithm-is-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/strong-password-hashing.yaml
- https://www.tenable.com/audits/items/CIS_Rocky_Linux_9_v2.0.0_L1_Server.audit:2d609941c2b24fb79693911316f3355b
- https://support.icompaas.com/support/solutions/articles/62000235467-ensure-strong-password-hashing-algorithm-is-configured
- https://secscan.acron.pl/centos7/5/3/4
- https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
- https://www.tenable.com/audits/items/CIS_CentOS_8_Server_v2.0.0_L1.audit:b7df167cea5928db5f6d8c986b62af54
- https://www.tenable.com/audits/items/CIS_Ubuntu_16.04_LTS_Server_v1.1.0_L1.audit:17a10459d68558c4ca8d0c80fe94c813
- https://bellatorcyber.com/blog/best-password-hashing-algorithms-of-2023
- https://auth0.com/blog/hashing-passwords-one-way-road-to-security/
- https://experienceleague.adobe.com/en/docs/commerce-operations/configuration-guide/security/password-hashing
- https://github.com/MVladislav/ansible-cis-ubuntu-2204/blob/main/README.md
