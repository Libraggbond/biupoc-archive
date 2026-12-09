---
title: uclibc-ng和uclibc 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: uclibc-ng
published: '2017-01-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iDs7J9aqKc5M90SIk8d8yq6c4r9VZhj_iONkT3bEmBea5YRTEauVRdUq0AOGOg1S06K1kbG6x1H8t-dDMmIWPY1V
references:
- https://nvd.nist.gov/vuln/detail/CVE-2021-27419
- https://app.opencve.io/cve/?vendor=uclibc-ng_project
- https://www.cvedetails.com/cve/CVE-2021-43523/
- http://vulert.com/vuln-db/debian-10-uclibc-135342
- https://007software.net/vuln-uclibc-ng-and-uclibc-memset-s-remote-code-execution-vulnerability/
- https://nvd.nist.gov/vuln/detail/cve-2021-43523
- https://www.bleepingcomputer.com/news/security/unpatched-dns-bug-affects-millions-of-routers-and-iot-devices/
- https://zone.ci/aliyun/ali_nonvd/266194.html
- https://avd.aliyun.com/detail?id=AVD-2021-43523
- https://www.nozominetworks.com/blog/nozomi-networks-discovers-unpatched-DNS-bug-in-popular-c-standard-library-putting-iot-at-risk/
---

# uclibc-ng和uclibc 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iDs7J9aqKc5M90SIk8d8yq6c4r9VZhj_iONkT3bEmBea5YRTEauVRdUq0AOGOg1S06K1kbG6x1H8t-dDMmIWPY1V) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：uclibc-ng
- **收录日期**：2017-01-28
- **PoC 状态**：Not yet public

## 描述

uclibc-ng和uclibc都是用于开发嵌入式Linux系统的C库。 uclibc-ng和uclibc中存在远程代码执行漏洞。攻击者可利用该漏洞在受影响设备上下文中执行任意代码，也可能造成拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2021-27419
- https://app.opencve.io/cve/?vendor=uclibc-ng_project
- https://www.cvedetails.com/cve/CVE-2021-43523/
- http://vulert.com/vuln-db/debian-10-uclibc-135342
- https://007software.net/vuln-uclibc-ng-and-uclibc-memset-s-remote-code-execution-vulnerability/
- https://nvd.nist.gov/vuln/detail/cve-2021-43523
- https://www.bleepingcomputer.com/news/security/unpatched-dns-bug-affects-millions-of-routers-and-iot-devices/
- https://zone.ci/aliyun/ali_nonvd/266194.html
- https://avd.aliyun.com/detail?id=AVD-2021-43523
- https://www.nozominetworks.com/blog/nozomi-networks-discovers-unpatched-DNS-bug-in-popular-c-standard-library-putting-iot-at-risk/
