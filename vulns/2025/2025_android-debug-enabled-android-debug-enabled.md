---
title: 'android-debug-enabled: Android Debug Enabled'
cve: ''
severity: 低危
type: ''
vendor: ''
product: android debug enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/android/debug-enabled.yaml
biupoc_url: https://poc.biu.life/ti/je4uBD8SJbV0RV6e_xTGjvMVXryAxpwJnLC3vDbhi8Byfc-7cl3Hyyp26iUgG3AUFdDyzBoLnoDT
references:
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/debug-enabled.yaml
- https://developer.android.com/privacy-and-security/risks/android-debuggable
- https://medium.com/@umairnehri9747/mass-scanning-android-malware-samples-52d4816a8f91
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.5
- https://developer.android.com/studio/debug/dev-options
- https://mas.owasp.org/MASTG/techniques/android/MASTG-TECH-0031/
- https://www.runzero.com/blog/android-debug-bridge/
- https://stackoverflow.com/questions/18716808/how-to-check-usb-debugging-enabled-programmatically
- https://www.hexnode.com/blogs/usb-debugging-in-android-devices-and-why-disable-it/
- https://android.stackexchange.com/questions/112040/how-to-enable-usb-debugging-in-android-if-forgotten-pattern-for-screen-unlock
---

# android-debug-enabled: Android Debug Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/je4uBD8SJbV0RV6e_xTGjvMVXryAxpwJnLC3vDbhi8Byfc-7cl3Hyyp26iUgG3AUFdDyzBoLnoDT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：android debug enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Android debug enabling was detected.

## PoC

```yaml
id: android-debug-enabled

info:
  name: Android Debug Enabled
  author: gaurang
  severity: low
  description: Android debug enabling was detected.
  tags: android,file

file:
  - extensions:
      - all
    matchers:
      - type: regex
        regex:
          - "android:debuggable=\"true\""
# digest: 4b0a00483046022100cfdce77a5228a040cc4f392823ba6da09f4354c46a36ab8a62f5c9764a12bcb2022100be8c7f78e71e49aaf693016a721125e7e6d7b88e376e7b30a6058459ed50e433:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_android-debug-enabled-android-debug-enabled.yaml`](../../pocs/2025/2025_android-debug-enabled-android-debug-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/android/debug-enabled.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/debug-enabled.yaml
- https://developer.android.com/privacy-and-security/risks/android-debuggable
- https://medium.com/@umairnehri9747/mass-scanning-android-malware-samples-52d4816a8f91
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.5
- https://developer.android.com/studio/debug/dev-options
- https://mas.owasp.org/MASTG/techniques/android/MASTG-TECH-0031/
- https://www.runzero.com/blog/android-debug-bridge/
- https://stackoverflow.com/questions/18716808/how-to-check-usb-debugging-enabled-programmatically
- https://www.hexnode.com/blogs/usb-debugging-in-android-devices-and-why-disable-it/
- https://android.stackexchange.com/questions/112040/how-to-enable-usb-debugging-in-android-if-forgotten-pattern-for-screen-unlock
