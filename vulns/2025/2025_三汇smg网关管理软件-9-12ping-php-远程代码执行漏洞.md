---
title: 三汇SMG网关管理软件 9-12ping.php 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: 三汇SMG网关管理软件
published: '2025-03-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gflhy6QQ1TkImLBQ4_L9hLX8IaNPQTTJMjDXnFR_OgKvmh5PeaIaFOnEOIx1KHF2C5_ChacAErO28XELaOO6AesV4vP3Tuh116sOuhVVA7vfy9DfH774miWARxE
references:
- https://www.secevery.com/toBugInfo?id=1904367485832708098
- https://mrxn.net/jswz/synway-9-12ping-rce.html
- https://blog.csdn.net/m0_50125527/article/details/146986341
- https://www.ddpoc.com/DVB-2025-8985.html
- https://avd.aliyun.com/detail?id=AVD-2025-1448
- https://blog.csdn.net/qq_43540348/article/details/146422005
- https://www.sentinelone.com/vulnerability-database/cve-2025-1448/
- https://github.com/advisories/GHSA-jvqp-365g-h5f5
- https://cert.kenet.or.ke/cve-2025-1448-synway-smg-gateway-management-software-command-injection-vulnerability
---

# 三汇SMG网关管理软件 9-12ping.php 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gflhy6QQ1TkImLBQ4_L9hLX8IaNPQTTJMjDXnFR_OgKvmh5PeaIaFOnEOIx1KHF2C5_ChacAErO28XELaOO6AesV4vP3Tuh116sOuhVVA7vfy9DfH774miWARxE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：三汇SMG网关管理软件
- **收录日期**：2025-03-25
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1904367485832708098
- https://mrxn.net/jswz/synway-9-12ping-rce.html
- https://blog.csdn.net/m0_50125527/article/details/146986341
- https://www.ddpoc.com/DVB-2025-8985.html
- https://avd.aliyun.com/detail?id=AVD-2025-1448
- https://blog.csdn.net/qq_43540348/article/details/146422005
- https://www.sentinelone.com/vulnerability-database/cve-2025-1448/
- https://github.com/advisories/GHSA-jvqp-365g-h5f5
- https://cert.kenet.or.ke/cve-2025-1448-synway-smg-gateway-management-software-command-injection-vulnerability
