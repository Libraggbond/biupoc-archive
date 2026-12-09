---
title: 'exposed-adb: Exposed Android Debug Bridge'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Android Debug Bridge
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/network/exposures/exposed-adb.yaml
biupoc_url: https://poc.biu.life/ti/hDZGTlEI-7PEq-wPuBYPIvcdY2DvPt699KR7ebheDSywDDdaYv49YEIsGz4JQsznDWnivM4DpGZHT815
references:
- https://pentest-tools.com/vulnerabilities-exploits/exposed-android-debug-bridge_24305
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/exposed-adb.yaml
- https://www.runzero.com/blog/android-debug-bridge/
- https://doublepulsar.com/root-bridge-how-thousands-of-internet-connected-android-devices-now-have-no-security-and-are-b46a68cb0f20
- https://www.thesslstore.com/blog/android-adb/
- https://www.bitdefender.com/en-us/blog/hotforsecurity/tens-of-thousands-of-android-devices-are-leaving-their-debug-port-exposed
- https://nvd.nist.gov/vuln/detail/CVE-2023-43488
- https://www.shadowserver.org/what-we-do/network-reporting/accessible-adb-report/
- https://medium.com/codetodeploy/from-nmap-to-root-what-open-adb-5555-lets-an-attacker-do-technical-journey-aec9403c431a
- https://thehackernews.com/2026/01/kimwolf-android-botnet-infects-over-2.html
- https://github.com/security007/Sword
- https://github.com/K3ysTr0K3R/DroidSniper
- https://en.wikipedia.org/wiki/Android_Debug_Bridge
- https://developer.android.com/tools/adb
---

# exposed-adb: Exposed Android Debug Bridge

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hDZGTlEI-7PEq-wPuBYPIvcdY2DvPt699KR7ebheDSywDDdaYv49YEIsGz4JQsznDWnivM4DpGZHT815) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Android Debug Bridge
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

An exposed Android debug bridge was discovered.

## PoC

```yaml
id: exposed-adb

info:
  name: Exposed Android Debug Bridge
  author: pdteam,pikpikcu
  severity: critical
  description: An exposed Android debug bridge was discovered.
  reference:
    - https://doublepulsar.com/root-bridge-how-thousands-of-internet-connected-android-devices-now-have-no-security-and-are-b46a68cb0f20
    - https://www.hackeracademy.org/how-to-hack-android-device-with-adb-android-debugging-bridge
    - https://www.securezoo.com/2018/06/thousands-of-android-devices-leave-debug-port-5555-exposed/
  metadata:
    max-request: 1
  tags: network,adb,rce,android,exposure,tcp,discovery

tcp:
  - inputs:
      - data: "434e584e0100000100001000ea000000445b0000bcb1a7b1"  # Generated using https://github.com/projectdiscovery/network-fingerprint
        type: hex

      - data: "686f73743a3a66656174757265733d7368656c6c5f76322c636d642c737461745f76322c6c735f76322c66697865645f707573685f6d6b6469722c617065782c6162622c66697865645f707573685f73796d6c696e6b5f74696d657374616d702c6162625f657865632c72656d6f756e745f7368656c6c2c747261636b5f6170702c73656e64726563765f76322c73656e64726563765f76325f62726f746c692c73656e64726563765f76325f6c7a342c73656e64726563765f76325f7a7374642c73656e64726563765f76325f6472795f72756e5f73656e642c6f70656e73637265656e5f6d646e73"
        type: hex

    host:
      - "{{Hostname}}"
    port: 5555

    matchers:
      - type: word
        words:
          - "device"
          - "product"
        condition: and
# digest: 4a0a00473045022100ffc766268ae67c1f0621cb028ce70ce90bc0c685ac0c777e9e2acdd4e5b992c502205c6673a77dfed7b36f25bcc4716f268e7f8c90cb76f2aa236cd81ecdd34ebd91:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-adb-exposed-android-debug-bridge.yaml`](../../pocs/2025/2025_exposed-adb-exposed-android-debug-bridge.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/network/exposures/exposed-adb.yaml
- https://pentest-tools.com/vulnerabilities-exploits/exposed-android-debug-bridge_24305
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/exposed-adb.yaml
- https://www.runzero.com/blog/android-debug-bridge/
- https://doublepulsar.com/root-bridge-how-thousands-of-internet-connected-android-devices-now-have-no-security-and-are-b46a68cb0f20
- https://www.thesslstore.com/blog/android-adb/
- https://www.bitdefender.com/en-us/blog/hotforsecurity/tens-of-thousands-of-android-devices-are-leaving-their-debug-port-exposed
- https://nvd.nist.gov/vuln/detail/CVE-2023-43488
- https://www.shadowserver.org/what-we-do/network-reporting/accessible-adb-report/
- https://medium.com/codetodeploy/from-nmap-to-root-what-open-adb-5555-lets-an-attacker-do-technical-journey-aec9403c431a
- https://thehackernews.com/2026/01/kimwolf-android-botnet-infects-over-2.html
- https://github.com/security007/Sword
- https://github.com/K3ysTr0K3R/DroidSniper
- https://en.wikipedia.org/wiki/Android_Debug_Bridge
- https://developer.android.com/tools/adb
