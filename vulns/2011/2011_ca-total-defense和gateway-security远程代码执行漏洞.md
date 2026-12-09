---
title: CA Total Defense和Gateway Security远程代码执行漏洞
cve: ''
severity: 严重
type: 缓冲区溢出
vendor: ''
product: CA Total Defense
published: '2011-07-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RxX7wPNBzJ1ltuRZx08wJtaFPOJ1fCgdIrTpzUaAEq7V3QaDlopHx3G_YIjA3c1XUQTZBDslJujEIXfFG5A7PjWS9Y_q3i_-PzxwCJjeJ3re45xVrFM
references:
- https://exchange.xforce.ibmcloud.com/vulnerabilities/68736
- https://www.zerodayinitiative.com/advisories/ZDI-11-237/
- https://vuldb.com/?id.58125
- https://seclists.org/bugtraq/2011/Jul/128
- https://www.tenablecloud.cn/plugins/nessus/55692
- https://cve.imfht.com/detail/CVE-2011-2667?lang=en
- https://www.nsfocus.net/vulndb/16720
- https://seclists.org/fulldisclosure/2011/Jul/257
---

# CA Total Defense和Gateway Security远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RxX7wPNBzJ1ltuRZx08wJtaFPOJ1fCgdIrTpzUaAEq7V3QaDlopHx3G_YIjA3c1XUQTZBDslJujEIXfFG5A7PjWS9Y_q3i_-PzxwCJjeJ3re45xVrFM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：缓冲区溢出
- **影响产品**：CA Total Defense
- **收录日期**：2011-07-29
- **PoC 状态**：Not yet public

## 描述

Computer Associates Total Defense是集成了反病毒、反间谍、网关安全、主机入侵防护系统等网络安全服务为一体的多层防护系统。Computer Associates Total Defense和Gateway Security中存在代码执行漏洞。此漏洞位于响应端口8080上的入站HTTP请求的Icihttp.exe模块(CA Gateway Security for HTTP)中。由于URL解析例程中的故障复制循环算法，远程未验证用户可能造成可利用的堆破坏条件，可造成在Gateway Security服务中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://exchange.xforce.ibmcloud.com/vulnerabilities/68736
- https://www.zerodayinitiative.com/advisories/ZDI-11-237/
- https://vuldb.com/?id.58125
- https://seclists.org/bugtraq/2011/Jul/128
- https://www.tenablecloud.cn/plugins/nessus/55692
- https://cve.imfht.com/detail/CVE-2011-2667?lang=en
- https://www.nsfocus.net/vulndb/16720
- https://seclists.org/fulldisclosure/2011/Jul/257
