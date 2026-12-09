---
title: 'android-minsdk-21: AndroidManifest.xml minSdkVersion Set to 21 (Insecure Minimum SDK Version)'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Android
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/android/android-minsdk-21.yaml
biupoc_url: https://poc.biu.life/ti/IPSFZWnlXX4ry66UKtuU-aaodRRlLEhXkby6HYzwrouRwQakFJB0QTxjFtYlfjUAudSYw9qHhh3vnntg-mLJsVk-EQAthM77BRdLUYZerYq7r8_1fSFpWVJ1fF_yeR4s4slBU4WwIf90HA
references:
- https://mas.owasp.org/MASTG/best-practices/MASTG-BEST-0010/
- https://orangeoma.zendesk.com/hc/en-us/articles/21447452711068-Recommended-minimum-Android-SDK-version
- https://research.digitalinterruption.com/2019/01/25/how-does-the-sdk-version-affect-the-security-of-android-applications/
- https://community.blackduck.com/s/article/Android-application-support-unsafe-SDK-versions
- https://developer.android.com/guide/topics/manifest/uses-sdk-element
---

# android-minsdk-21: AndroidManifest.xml minSdkVersion Set to 21 (Insecure Minimum SDK Version)

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IPSFZWnlXX4ry66UKtuU-aaodRRlLEhXkby6HYzwrouRwQakFJB0QTxjFtYlfjUAudSYw9qHhh3vnntg-mLJsVk-EQAthM77BRdLUYZerYq7r8_1fSFpWVJ1fF_yeR4s4slBU4WwIf90HA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Android
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The AndroidManifest.xml file specifies the minSdkVersion as 21, which permits the application to run on devices with outdated Android versions. Older Android platforms may lack essential security features and are more likely to contain known vulnerabilities, increasing the overall risk to the application and its users.

## PoC

```yaml
id: android-minsdk-21

info:
  name: AndroidManifest.xml minSdkVersion Set to 21 (Insecure Minimum SDK Version)
  author: Th3l0newolf
  severity: medium
  description: |
    The AndroidManifest.xml file specifies the minSdkVersion as 21, which permits the application to run on devices with outdated Android versions. Older Android platforms may lack essential security features and are more likely to contain known vulnerabilities, increasing the overall risk to the application and its users.
  metadata:
    verified: true
    github-query: path:**/AndroidManifest.xml
  tags: android,file

file:
  - extensions:
      - xml

    matchers:
      - type: regex
        part: body
        regex:
          - "android:minSdkVersion\\s*=\\s*['\"]21['\"]"
# digest: 4a0a00473045022100db31ac3dc79f5a0d16e07cb7b5b5ba6fee98cb1b330a700e229a0dc9acfd421c02202b02d824b74ffd5db6129527a8f2892238d26e23248662526c66799ad8d4a084:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_android-minsdk-21-androidmanifest-xml-minsdkversion-set-to-21-insecure-minimum-sdk-version.yaml`](../../pocs/2025/2025_android-minsdk-21-androidmanifest-xml-minsdkversion-set-to-21-insecure-minimum-sdk-version.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/android/android-minsdk-21.yaml
- https://mas.owasp.org/MASTG/best-practices/MASTG-BEST-0010/
- https://orangeoma.zendesk.com/hc/en-us/articles/21447452711068-Recommended-minimum-Android-SDK-version
- https://research.digitalinterruption.com/2019/01/25/how-does-the-sdk-version-affect-the-security-of-android-applications/
- https://community.blackduck.com/s/article/Android-application-support-unsafe-SDK-versions
- https://developer.android.com/guide/topics/manifest/uses-sdk-element
