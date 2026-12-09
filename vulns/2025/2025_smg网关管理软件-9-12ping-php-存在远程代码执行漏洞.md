---
title: SMG网关管理软件 /9-12ping.php 存在远程代码执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: SMG网关管理软件
published: '2025-03-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0VPz7NhIQ8oli_2n3_Q6j0tkj-wL5uOF8kiPbymtW8PzWBykMhlo4H8sovMdoHvki009E7DnuuVjCspRl2v05QX9-S8xdGimoLgLct079JQwMF-YJ7SgcLDWXwkI
references:
- https://mrxn.net/jswz/synway-9-12ping-rce.html
- https://www.ddpoc.com/DVB-2025-8985.html
- https://blog.csdn.net/m0_50125527/article/details/146986341
- https://www.secevery.com/toBugInfo?id=1904367485832708098
- https://avd.aliyun.com/detail?id=AVD-2025-1448
- https://www.h3c.com/cn/d_202504/2407353_30003_0.htm
- https://www.wlaqsys.com/archives/12389
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://blog.csdn.net/misu6/article/details/146351373
- https://www.sentinelone.com/vulnerability-database/cve-2025-1448/
- https://cve.imfht.com/detail/CVE-2025-1448?lang=en
---

# SMG网关管理软件 /9-12ping.php 存在远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0VPz7NhIQ8oli_2n3_Q6j0tkj-wL5uOF8kiPbymtW8PzWBykMhlo4H8sovMdoHvki009E7DnuuVjCspRl2v05QX9-S8xdGimoLgLct079JQwMF-YJ7SgcLDWXwkI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：SMG网关管理软件
- **收录日期**：2025-03-20
- **PoC 状态**：Not yet public

## 描述

SynwaySMG网关管理软件是由东进技术（Synway）开发的软件。东进技术是一家专注于通信领域的高科技企业，主要提供语音板卡、网关、呼叫中心等产品和解决方案。SMG网关管理软件主要用于管理和配置Synway的语音网关设备，支持多种通信协议和功能，适用于企业通信、呼叫中心等场景，SMG网关管理软件/9-12ping.php 存在远程代码执行漏洞，攻击者可利用此漏洞执行任意命令，接管服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/synway-9-12ping-rce.html
- https://www.ddpoc.com/DVB-2025-8985.html
- https://blog.csdn.net/m0_50125527/article/details/146986341
- https://www.secevery.com/toBugInfo?id=1904367485832708098
- https://avd.aliyun.com/detail?id=AVD-2025-1448
- https://www.h3c.com/cn/d_202504/2407353_30003_0.htm
- https://www.wlaqsys.com/archives/12389
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://blog.csdn.net/misu6/article/details/146351373
- https://www.sentinelone.com/vulnerability-database/cve-2025-1448/
- https://cve.imfht.com/detail/CVE-2025-1448?lang=en
