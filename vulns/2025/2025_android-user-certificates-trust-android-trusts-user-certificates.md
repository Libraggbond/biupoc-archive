---
title: 'android-user-certificates-trust: Android Trusts User Certificates'
cve: ''
severity: 中危
type: ''
vendor: ''
product: android user certificates trust
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/android/android-user-certificates-trust.yaml
biupoc_url: https://poc.biu.life/ti/duZ8xzXSlKdmZHvAg6ASaN9Cpb3TyEAwqBP3BLPS83fP3NcjEJmvJ8aI4ePTgc_KkDfKEG7pElBm_QcrCYSfjBM8xGlvas4bgQ
references:
- https://developer.android.com/privacy-and-security/security-config
- https://stackoverflow.com/questions/56295458/how-to-trust-a-user-added-certificate-in-android
- https://github.com/NVISOsecurity/AlwaysTrustUserCerts
- https://httptoolkit.com/blog/android-11-trust-ca-certificates/
- https://security.stackexchange.com/questions/272686/move-a-user-ca-cert-to-a-trusted-root-cert-in-android-13
- https://www.digicert.com/blog/official-list-trusted-root-certificates-android
- https://github.com/lupohan44/TrustUserCertificates
- https://developer.android.com/privacy-and-security/security-ssl
- https://httptoolkit.com/blog/intercepting-android-https/
- https://stackoverflow.com/questions/71988331/how-do-i-trust-a-certificate-on-android-device
---

# android-user-certificates-trust: Android Trusts User Certificates

> 数据来源：[BiuPoC](https://poc.biu.life/ti/duZ8xzXSlKdmZHvAg6ASaN9Cpb3TyEAwqBP3BLPS83fP3NcjEJmvJ8aI4ePTgc_KkDfKEG7pElBm_QcrCYSfjBM8xGlvas4bgQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：android user certificates trust
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The application is configured to trust user-added certificates, which may allow an attacker to perform MITM attacks.

## PoC

```yaml
id: android-user-certificates-trust

info:
  name: Android Trusts User Certificates
  author: Th3l0newolf
  severity: medium
  description: |
    The application is configured to trust user-added certificates, which may allow an attacker to perform MITM attacks.
  reference:
    - https://developer.android.com/training/articles/security-config#TrustingUserCerts
  tags: file,android

file:
  - extensions:
      - xml

    matchers:
      - type: regex
        part: body
        regex:
          - '<certificates[^>]*\bsrc\s*=\s*"user"[^>]*/?>'
# digest: 4b0a00483046022100c49354d00cb21a14592d95fd090b3eab3db68873ef1922c543ab32e9098ca43c022100ce6675e4885679631dbf292c42c4f1de0964472b2d3fc7312744f1956962f867:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_android-user-certificates-trust-android-trusts-user-certificates.yaml`](../../pocs/2025/2025_android-user-certificates-trust-android-trusts-user-certificates.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/android/android-user-certificates-trust.yaml
- https://developer.android.com/privacy-and-security/security-config
- https://stackoverflow.com/questions/56295458/how-to-trust-a-user-added-certificate-in-android
- https://github.com/NVISOsecurity/AlwaysTrustUserCerts
- https://httptoolkit.com/blog/android-11-trust-ca-certificates/
- https://security.stackexchange.com/questions/272686/move-a-user-ca-cert-to-a-trusted-root-cert-in-android-13
- https://www.digicert.com/blog/official-list-trusted-root-certificates-android
- https://github.com/lupohan44/TrustUserCertificates
- https://developer.android.com/privacy-and-security/security-ssl
- https://httptoolkit.com/blog/intercepting-android-https/
- https://stackoverflow.com/questions/71988331/how-do-i-trust-a-certificate-on-android-device
