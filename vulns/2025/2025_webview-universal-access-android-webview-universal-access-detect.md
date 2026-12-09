---
title: 'webview-universal-access: Android WebView Universal Access - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: webview universal access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/android/webview-universal-access.yaml
biupoc_url: https://poc.biu.life/ti/b9QxrTVTmF8WBzZxhiYy4dcOXtpl90oj2IL5VVBU6v-LHNtwBhqBlmf2WYg2t8r48AAgOgCIJNHjNLNa3fgqt_03VpAwgT7HLAzwy_A3obbW
references:
- https://developer.android.com/privacy-and-security/risks/webview-unsafe-file-inclusion
- https://medium.com/@youssefhussein212103168/exploiting-insecure-android-webview-with-setallowuniversalaccessfromfileurls-c7f4f7a8db9c
- https://alesandroortiz.com/articles/uxss-android-webview-cve-2020-6506/
- https://hacktricks.wiki/en/mobile-pentesting/android-app-pentesting/webview-attacks.html
- https://mas.owasp.org/MASTG-KNOW-0018/
- https://oversecured.com/blog/android-security-checklist-webview
- https://www.varutra.com/all-you-need-to-know-about-android-webview-vulnerabilities/
- https://cve.imfht.com/poc_detail/9749631b077888e3e2f570719aeccfc5fc0fd205?lang=en
- https://github.com/projectdiscovery/nuclei-templates/blob/main/file/android/webview-universal-access.yaml
- https://github.com/utkarsh24122/apknuke
---

# webview-universal-access: Android WebView Universal Access - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b9QxrTVTmF8WBzZxhiYy4dcOXtpl90oj2IL5VVBU6v-LHNtwBhqBlmf2WYg2t8r48AAgOgCIJNHjNLNa3fgqt_03VpAwgT7HLAzwy_A3obbW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：webview universal access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Android WebView Universal Access enabling was detected.

## PoC

```yaml
id: webview-universal-access

info:
  name: Android WebView Universal Access - Detect
  author: gaurang
  severity: medium
  description: Android WebView Universal Access enabling was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  tags: android,file,webview

file:
  - extensions:
      - all
    matchers:
      - type: word
        words:
          - "Landroid/webkit/WebSettings;->setAllowUniversalAccessFromFileURLs(Z)V"
# digest: 4a0a004730450220244279d551ed3d6c7866e2cda38b56b84243b747d999aeeb5c461bca9abfc494022100eacf68ac27db623c24f07c1a8f8674a1f15822d6bc5ac4ce4b958c9452dde437:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_webview-universal-access-android-webview-universal-access-detect.yaml`](../../pocs/2025/2025_webview-universal-access-android-webview-universal-access-detect.yaml)


## 参考链接

- https://developer.android.com/privacy-and-security/risks/webview-unsafe-file-inclusion
- https://medium.com/@youssefhussein212103168/exploiting-insecure-android-webview-with-setallowuniversalaccessfromfileurls-c7f4f7a8db9c
- https://alesandroortiz.com/articles/uxss-android-webview-cve-2020-6506/
- https://hacktricks.wiki/en/mobile-pentesting/android-app-pentesting/webview-attacks.html
- https://mas.owasp.org/MASTG-KNOW-0018/
- https://oversecured.com/blog/android-security-checklist-webview
- https://www.varutra.com/all-you-need-to-know-about-android-webview-vulnerabilities/
- https://cve.imfht.com/poc_detail/9749631b077888e3e2f570719aeccfc5fc0fd205?lang=en
- https://github.com/projectdiscovery/nuclei-templates/blob/main/file/android/webview-universal-access.yaml
- https://github.com/utkarsh24122/apknuke
