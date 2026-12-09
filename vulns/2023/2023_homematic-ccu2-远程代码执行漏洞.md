---
title: Homematic CCU2 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Homematic CCU2
published: '2023-09-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0aYzjvDlfnth90pKcLa5Ix53tj3EQXsFx9LGClje3o-YoHdmOk7UlMbB5XOgT8FFk3mbfru9G1KejzMPVxR6vA40
references:
- https://avd.aliyun.com/detail?id=AVD-2018-7297
- https://www.ddpoc.com/DVB-2021-1104.html
- https://psytester.github.io/CVE-2019-14985/
- https://www.exploit-db.com/exploits/45052
- https://nvd.nist.gov/vuln/detail/cve-2021-33032
- https://www.nsfocus.net/vulndb/57776
- https://secfault-security.com/advisories/cve2018-7297.html
- https://www.exploit-db.com/exploits/44368
- https://atomic111.github.io/article/homematic-ccu2-remote-code-execution
- https://nvd.nist.gov/vuln/detail/CVE-2019-14985
- https://psytester.github.io/CVE-2019-16199/
- https://novag.github.io/posts/homematic-unauthenticated-remote-code-execution/
- https://www.cve.org/CVERecord?id=CVE-2018-7297
---

# Homematic CCU2 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0aYzjvDlfnth90pKcLa5Ix53tj3EQXsFx9LGClje3o-YoHdmOk7UlMbB5XOgT8FFk3mbfru9G1KejzMPVxR6vA40) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Homematic CCU2
- **收录日期**：2023-09-05
- **PoC 状态**：Not yet public

## 描述

eQ-3 AG Homematic CCU2是德国eQ-3公司的一款用于控制智能家居设备的中央控制单元。 eQ-3 AG Homematic CCU2 存在远程代码执行漏洞。攻击者可利用该漏洞创建或覆盖任意文件或在设备上安装恶意软件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2018-7297
- https://www.ddpoc.com/DVB-2021-1104.html
- https://psytester.github.io/CVE-2019-14985/
- https://www.exploit-db.com/exploits/45052
- https://nvd.nist.gov/vuln/detail/cve-2021-33032
- https://www.nsfocus.net/vulndb/57776
- https://secfault-security.com/advisories/cve2018-7297.html
- https://www.exploit-db.com/exploits/44368
- https://atomic111.github.io/article/homematic-ccu2-remote-code-execution
- https://nvd.nist.gov/vuln/detail/CVE-2019-14985
- https://psytester.github.io/CVE-2019-16199/
- https://novag.github.io/posts/homematic-unauthenticated-remote-code-execution/
- https://www.cve.org/CVERecord?id=CVE-2018-7297
