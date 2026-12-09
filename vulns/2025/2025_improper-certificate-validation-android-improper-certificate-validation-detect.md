---
title: 'improper-certificate-validation: Android Improper Certificate Validation - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Android
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/android/certificate-validation.yaml
biupoc_url: https://poc.biu.life/ti/Tl5vgb7ewCS03rY6Ui1UaGVmwHo2cF1hHurdS86v_VwkQNFt6I3dB7sdTOuUAavhuTs5nbj5u_ZDWMqpf4Hewlu0tc68o5mW67mRA_BE2AOAXsuylQ
references:
- https://cwe.mitre.org/data/definitions/295.html
- https://community.veracode.com/s/question/0D53n00008fG04YCAS/how-to-fix-improper-validation-of-certificate-with-hostmismatch-cwe-id-297-in-android
- https://github.com/stripe/stripe-android/issues/613
- https://mas.owasp.org/MASWE-0052/
- https://securew2.com/blog/android-11-server-certificate-validation-error-solution
- https://medium.com/@dimitrios_/how-to-test-ssl-tls-certificate-validation-on-android-applications-via-smali-code-ced7a021077e
- https://developer.android.com/privacy-and-security/risks/unsafe-trustmanager
- https://www.guardsquare.com/blog/insecure-tls-certificate-checking-in-android-apps
- https://sourcery.ai/vulnerabilities/improper-certificate-validation
- https://www.twcert.org.tw/en/cp-139-10751-23871-2.html
---

# improper-certificate-validation: Android Improper Certificate Validation - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Tl5vgb7ewCS03rY6Ui1UaGVmwHo2cF1hHurdS86v_VwkQNFt6I3dB7sdTOuUAavhuTs5nbj5u_ZDWMqpf4Hewlu0tc68o5mW67mRA_BE2AOAXsuylQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Android
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Android improper certificate validation was detected.

## PoC

```yaml
id: improper-certificate-validation

info:
  name: Android Improper Certificate Validation - Detect
  author: gaurang
  severity: medium
  description: Android improper certificate validation was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  tags: android,file

file:
  - extensions:
      - all
    matchers:
      - type: word
        words:
          - "Landroid/webkit/SslErrorHandler;->proceed()V"
# digest: 4a0a0047304502203a5b4da3f1e3509a4b87979b577ff32582a0e97a8592efd9da2249787b69766f022100a143c64fd79c5b864de39f00692ccec0cd868b1050bc18671ec61808aeb0fe31:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_improper-certificate-validation-android-improper-certificate-validation-detect.yaml`](../../pocs/2025/2025_improper-certificate-validation-android-improper-certificate-validation-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/android/certificate-validation.yaml
- https://cwe.mitre.org/data/definitions/295.html
- https://community.veracode.com/s/question/0D53n00008fG04YCAS/how-to-fix-improper-validation-of-certificate-with-hostmismatch-cwe-id-297-in-android
- https://github.com/stripe/stripe-android/issues/613
- https://mas.owasp.org/MASWE-0052/
- https://securew2.com/blog/android-11-server-certificate-validation-error-solution
- https://medium.com/@dimitrios_/how-to-test-ssl-tls-certificate-validation-on-android-applications-via-smali-code-ced7a021077e
- https://developer.android.com/privacy-and-security/risks/unsafe-trustmanager
- https://www.guardsquare.com/blog/insecure-tls-certificate-checking-in-android-apps
- https://sourcery.ai/vulnerabilities/improper-certificate-validation
- https://www.twcert.org.tw/en/cp-139-10751-23871-2.html
