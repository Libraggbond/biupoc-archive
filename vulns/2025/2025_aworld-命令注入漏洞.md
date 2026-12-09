---
title: AWorld 命令注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: AWorld
published: '2025-05-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/n8_B9MYsV7cBDJSj4F-Gyc8m-7smDagiy_sPRYTWlOYw6EkCNhyMmpn3w1qgyzA7X9UmCQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-4032
- https://github.com/advisories/GHSA-jmjf-mfhm-j3gf
- https://avd.aliyun.com/detail?id=AVD-2025-4032
- https://github.com/inclusionAI/AWorld/issues/38
- https://cve.imfht.com/detail/CVE-2025-4032
- https://vulert.com/vuln-db/CVE-2025-4032
- https://vuldb.com/vuln/306395
- https://access.redhat.com/security/cve/cve-2025-4032
---

# AWorld 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/n8_B9MYsV7cBDJSj4F-Gyc8m-7smDagiy_sPRYTWlOYw6EkCNhyMmpn3w1qgyzA7X9UmCQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：AWorld
- **收录日期**：2025-05-01
- **PoC 状态**：Not yet public

## 描述

AWorld是inclusionAI开源的一个轻松构建、评估和运行通用多代理协助程序。 AWorld存在命令注入漏洞，该漏洞源于对函数subprocess.run/subprocess.Popen的错误操作导致os命令注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-4032
- https://github.com/advisories/GHSA-jmjf-mfhm-j3gf
- https://avd.aliyun.com/detail?id=AVD-2025-4032
- https://github.com/inclusionAI/AWorld/issues/38
- https://cve.imfht.com/detail/CVE-2025-4032
- https://vulert.com/vuln-db/CVE-2025-4032
- https://vuldb.com/vuln/306395
- https://access.redhat.com/security/cve/cve-2025-4032
