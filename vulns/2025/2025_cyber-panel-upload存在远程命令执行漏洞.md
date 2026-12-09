---
title: Cyber Panel upload存在远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Panel
published: '2025-02-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5xUTbbZQf277gPUt9SZY9Gbp4Mf0ZchWM8UnCSGiOtsdlTzQb5Bj2E9KUp6WwQOs5RIgAS2W1Y5QwgHAmDiv6HXzUJXunxWH6mDw
references:
- https://cn-sec.com/archives/3387854.html
- https://www.ddpoc.com/DVB-2025-8841.html
- https://blog.csdn.net/qq_37865996/article/details/143472992
- https://blog.csdn.net/mashiro_hibiki/article/details/143635280
- https://www.secrss.com/articles/71753
- https://cve.imfht.com/detail/CVE-2024-51568
- https://nvd.nist.gov/vuln/detail/CVE-2024-51568
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/cyberpanel/cyberpanel%E6%9C%AA%E6%8E%88%E6%9D%83%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.venustech.com.cn/new_type/aqtg/20241029/27992.html
- https://censys.com/advisory/cve-2024-51567/
- https://github.com/advisories/GHSA-q2hv-8prh-hr3r
- https://www.sentinelone.com/vulnerability-database/cve-2024-51568/
---

# Cyber Panel upload存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5xUTbbZQf277gPUt9SZY9Gbp4Mf0ZchWM8UnCSGiOtsdlTzQb5Bj2E9KUp6WwQOs5RIgAS2W1Y5QwgHAmDiv6HXzUJXunxWH6mDw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Panel
- **收录日期**：2025-02-24
- **PoC 状态**：Not yet public

## 描述

CyberPanel 是一个开源的托管控制面板，它是为 VPS 和 Dedicated Servers设计的，用于简化网站和服务的管理。它提供了易于使用的界面，允许用户进行各种服务器管理和网站托管任务，例如创建和管理网站、电子邮件账户、数据库和 DNS记录。CyberPanel upload存在远程命令执行漏洞，攻击者可利用该漏洞获取系统权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3387854.html
- https://www.ddpoc.com/DVB-2025-8841.html
- https://blog.csdn.net/qq_37865996/article/details/143472992
- https://blog.csdn.net/mashiro_hibiki/article/details/143635280
- https://www.secrss.com/articles/71753
- https://cve.imfht.com/detail/CVE-2024-51568
- https://nvd.nist.gov/vuln/detail/CVE-2024-51568
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/cyberpanel/cyberpanel%E6%9C%AA%E6%8E%88%E6%9D%83%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.venustech.com.cn/new_type/aqtg/20241029/27992.html
- https://censys.com/advisory/cve-2024-51567/
- https://github.com/advisories/GHSA-q2hv-8prh-hr3r
- https://www.sentinelone.com/vulnerability-database/cve-2024-51568/
