---
title: 'android-debug-database-exposed: Android Debug Manager'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Android Debug Manager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/android-debug-database-exposed.yaml
biupoc_url: https://poc.biu.life/ti/sxQjWGnt8m9_dtV9Kwghr4_JBPyIJd9vlCkecSg4QpTPSbqvoRFSvsLsXn5wWZOmBbyJNpQJNUheqK4BtAndBB7GxVoxfA
references:
- https://github.com/amitshekhariitbhu/android-debug-database
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/android-debug-database-exposed.yaml
- https://pentest-tools.com/vulnerabilities-exploits/exposed-android-debug-bridge_24305
- https://developer.android.com/studio/inspect/database
- https://www.runzero.com/blog/android-debug-bridge/
- https://www.bitdefender.com/en-us/blog/hotforsecurity/tens-of-thousands-of-android-devices-are-leaving-their-debug-port-exposed
- https://github.com/amitshekhariitbhu/Android-Debug-Database
---

# android-debug-database-exposed: Android Debug Manager

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sxQjWGnt8m9_dtV9Kwghr4_JBPyIJd9vlCkecSg4QpTPSbqvoRFSvsLsXn5wWZOmBbyJNpQJNUheqK4BtAndBB7GxVoxfA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Android Debug Manager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Android Debug Manger is exposed.

## PoC

```yaml
id: android-debug-database-exposed

info:
  name: Android Debug Manager
  author: dhiyaneshDK
  severity: low
  description: Android Debug Manger is exposed.
  metadata:
    max-request: 1
    shodan-query: http.title:"Android Debug Database"
  tags: unauth,android,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>Android Debug Database</title>'

      - type: status
        status:
          - 200
# digest: 490a00463044022006e8be7952c4e53f62de4fea02d7e17c215f02d73603498e86f2411947ad75a502200b2af2e632d1b604609853eb2707d4b67b2445101ce20daf893b6055d123cb7a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_android-debug-database-exposed-android-debug-manager.yaml`](../../pocs/2025/2025_android-debug-database-exposed-android-debug-manager.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/android-debug-database-exposed.yaml
- https://github.com/amitshekhariitbhu/android-debug-database
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/android-debug-database-exposed.yaml
- https://pentest-tools.com/vulnerabilities-exploits/exposed-android-debug-bridge_24305
- https://developer.android.com/studio/inspect/database
- https://www.runzero.com/blog/android-debug-bridge/
- https://www.bitdefender.com/en-us/blog/hotforsecurity/tens-of-thousands-of-android-devices-are-leaving-their-debug-port-exposed
- https://github.com/amitshekhariitbhu/Android-Debug-Database
