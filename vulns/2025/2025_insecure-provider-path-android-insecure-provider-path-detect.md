---
title: 'insecure-provider-path: Android Insecure Provider Path - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Android
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/android/provider-path.yaml
biupoc_url: https://poc.biu.life/ti/2Yu-OGYz9T8mhJ0FCuILH11fuR2v8CrMq6iJJjHnBqoCLhLHdtKrU3YH9E2B4-kwDCzuLOEY4syx34wN7XtzUdXOAWFb3wZSQpEl
references:
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/utkarsh24122/apknuke
- https://docs.ostorlab.co/kb/APK_FILE_PROVIDER_PERMISSIVE_EXTERNAL_PATH/index.html
- https://developer.android.com/privacy-and-security/risks/file-providers
- https://medium.com/@0xk3r0/insecure-root-path-fileprovider-config-leading-to-path-traversal-vulnerability-7be2d6994aaf
- https://erev0s.com/blog/exploiting-content-providers-through-an-insecure-setresult-implementation/
- https://oversecured.com/blog/content-providers-and-the-potential-weak-spots-they-can-have
- https://itsfading.github.io/posts/Insecureshop-Android-Vulnerable-Application-Writeup/
---

# insecure-provider-path: Android Insecure Provider Path - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2Yu-OGYz9T8mhJ0FCuILH11fuR2v8CrMq6iJJjHnBqoCLhLHdtKrU3YH9E2B4-kwDCzuLOEY4syx34wN7XtzUdXOAWFb3wZSQpEl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Android
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Android insecure provider path was detected.

## PoC

```yaml
id: insecure-provider-path

info:
  name: Android Insecure Provider Path - Detect
  author: gaurang
  severity: medium
  description: Android insecure provider path was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  tags: android,file

file:
  - extensions:
      - all
    matchers:
      - type: regex
        regex:
          - "root-path name=\"[0-9A-Za-z\\-_]{1,10}\" path=\".\""
          - "root-path name=\"[0-9A-Za-z\\-_]{1,10}\" path=\"\""
# digest: 490a0046304402203858f341ea554b0d4fc99b0e4e7336a9cecb33181dc4a28cb813f41a7ebd9c7702201a1219bef1b82e16e9053e4378711c63bdf192cca96727fca2cddc07f0ba4a20:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_insecure-provider-path-android-insecure-provider-path-detect.yaml`](../../pocs/2025/2025_insecure-provider-path-android-insecure-provider-path-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/android/provider-path.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/utkarsh24122/apknuke
- https://docs.ostorlab.co/kb/APK_FILE_PROVIDER_PERMISSIVE_EXTERNAL_PATH/index.html
- https://developer.android.com/privacy-and-security/risks/file-providers
- https://medium.com/@0xk3r0/insecure-root-path-fileprovider-config-leading-to-path-traversal-vulnerability-7be2d6994aaf
- https://erev0s.com/blog/exploiting-content-providers-through-an-insecure-setresult-implementation/
- https://oversecured.com/blog/content-providers-and-the-potential-weak-spots-they-can-have
- https://itsfading.github.io/posts/Insecureshop-Android-Vulnerable-Application-Writeup/
