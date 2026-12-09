---
title: Fortinet FortiWeb SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: fortinet
product: Fortinet FortiWeb
published: '2025-07-15 16:12:37'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Op5JSnTYdZmU2H9WvXKSJyMnri7o3g4NiwL_8rwdMGZqhmMClfZ9HyiIG9kPMGI5P3RTzJ7vjrA
references:
- https://fortiguard.fortinet.com/psirt/FG-IR-25-151
- https://nvd.nist.gov/vuln/detail/CVE-2025-25257
- https://labs.watchtowr.com/pre-auth-sql-injection-to-rce-fortinet-fortiweb-fabric-connector-cve-2025-25257/
- https://avd.aliyun.com/detail?id=AVD-2025-25257
- https://www.gm7.org/archives/1847
- https://www.ithome.com.tw/news/169971
- https://cloud.tencent.com/developer/article/2549786
- https://www.cnblogs.com/gobybot/p/18988165
- https://zeropath.com/blog/fortinet-fortiweb-cve-2025-25257-sql-injection-rce
- https://www.anquanke.com/post/id/309696
- https://thehackernews.com/2025/07/fortinet-releases-patch-for-critical.html
- https://gbhackers.com/fortiweb-sql-injection-vulnerability/
---

# Fortinet FortiWeb SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Op5JSnTYdZmU2H9WvXKSJyMnri7o3g4NiwL_8rwdMGZqhmMClfZ9HyiIG9kPMGI5P3RTzJ7vjrA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：Fortinet FortiWeb
- **收录日期**：2025-07-15 16:12:37
- **PoC 状态**：Not yet public

## 描述

Fortinet FortiWeb 存在SQL注入漏洞，该漏洞源于Fortinet FortiWeb Fabric Connector 组件在认证处理中没有严格校验输入参数，攻击者可在 Authorization: Bearer 头中注入恶意SQL语句，实现远程代码执行获取服务器权限。影响版本：7.6.0 <= FortiWeb <= 7.6.37.4.0 <= FortiWeb <= 7.4.77.2.0 <= FortiWeb <= 7.2.107.0.0 <= FortiWeb <= 7.0.10

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://fortiguard.fortinet.com/psirt/FG-IR-25-151
- https://nvd.nist.gov/vuln/detail/CVE-2025-25257
- https://labs.watchtowr.com/pre-auth-sql-injection-to-rce-fortinet-fortiweb-fabric-connector-cve-2025-25257/
- https://avd.aliyun.com/detail?id=AVD-2025-25257
- https://www.gm7.org/archives/1847
- https://www.ithome.com.tw/news/169971
- https://cloud.tencent.com/developer/article/2549786
- https://www.cnblogs.com/gobybot/p/18988165
- https://zeropath.com/blog/fortinet-fortiweb-cve-2025-25257-sql-injection-rce
- https://www.anquanke.com/post/id/309696
- https://thehackernews.com/2025/07/fortinet-releases-patch-for-critical.html
- https://gbhackers.com/fortiweb-sql-injection-vulnerability/
