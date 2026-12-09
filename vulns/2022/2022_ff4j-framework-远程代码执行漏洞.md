---
title: ff4j framework 远程代码执行漏洞
cve: ''
severity: 严重
type: 其他
vendor: ''
product: ff4j framework
published: '2022-12-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LFVrfy0FDEEmOAF4-PvQ6XqNyhE8n27GoJlX0zWeW5_BDvdf7Lw6IF4gBlfL4KU1ov9YloxojX5NgaqDYCacg9ks
references:
- https://avd.aliyun.com/detail?id=AVD-2022-44262
- https://github.com/advisories/GHSA-65hj-9ppw-77xc
- https://nvd.nist.gov/vuln/detail/CVE-2022-44262
- https://security.snyk.io/vuln/SNYK-JAVA-ORGFF4J-3152484
- https://github.com/ff4j/ff4j/issues/624
- https://www.cvedetails.com/cve/CVE-2022-44262/
- https://pulsesecurity.co.nz/advisories/Insecure-YAML-Deserialisation
---

# ff4j framework 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LFVrfy0FDEEmOAF4-PvQ6XqNyhE8n27GoJlX0zWeW5_BDvdf7Lw6IF4gBlfL4KU1ov9YloxojX5NgaqDYCacg9ks) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：ff4j framework
- **收录日期**：2022-12-10
- **PoC 状态**：Not yet public

## 描述

FF4J 中某接口存在任意类实例化漏洞。在存在特定依赖的情况下，攻击者可构造恶意请求造成远程代码执行。官方已于 https://github.com/ff4j/ff4j/pull/625 中修复该漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2022-44262
- https://github.com/advisories/GHSA-65hj-9ppw-77xc
- https://nvd.nist.gov/vuln/detail/CVE-2022-44262
- https://security.snyk.io/vuln/SNYK-JAVA-ORGFF4J-3152484
- https://github.com/ff4j/ff4j/issues/624
- https://www.cvedetails.com/cve/CVE-2022-44262/
- https://pulsesecurity.co.nz/advisories/Insecure-YAML-Deserialisation
