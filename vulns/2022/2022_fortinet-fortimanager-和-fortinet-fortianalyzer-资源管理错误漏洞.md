---
title: Fortinet FortiManager 和 Fortinet FortiAnalyzer 资源管理错误漏洞
cve: ''
severity: 严重
type: 其他
vendor: fortinet
product: Fortinet FortiManager
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DD38Rj6EeGsHxOJSwnsuso9oOEWUqNZP6zH7s5I5UZAM8BnDHTveFhFf3Gwj-a95zxbKu21MWiz3ViFGcABQ2s4nXvSUfRpuVjzABkh3qF6JhG15-g
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-22212
- https://avd.aliyun.com/detail?id=AVD-2024-32116
- https://cve.imfht.com/?product=Fortinet+FortiAnalyzer&page=2
- https://www.anquanke.com/post/id/301288
- https://cve.circl.lu/cve/CVE-2019-17657
- https://xhnic.cumt.edu.cn/38/ea/c20548a604394/page.htm
- https://www.tenablecloud.cn/plugins/nessus/301715
- https://www.secrss.com/articles/71624
- https://www.hkcert.org/tc/security-bulletin/fortinet-products-multiple-vulnerabilities_20260312
- https://www.nsfocus.net/vulndb/113099
- https://it.ruc.edu.cn/wlaq/6ef72ef1464d44fdac239768f26df3fb.htm
- https://cert.360.cn/warning/detail?id=1771e3889542ed771aaf730b92961c6e
- https://www.fortiguard.com/psirt/FG-IR-24-423
- https://thehackernews.com/2024/10/fortinet-warns-of-critical.html
- https://app.opencve.io/cve/?product=fortianalyzer&vendor=fortinet
- https://fortiguard.fortinet.com/psirt/FG-IR-24-127
- https://www.rescana.com/post/critical-fortinet-vulnerabilities-exposed-risks-to-fortianalyzer-fortimanager-fortios-and-fortis
---

# Fortinet FortiManager 和 Fortinet FortiAnalyzer 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DD38Rj6EeGsHxOJSwnsuso9oOEWUqNZP6zH7s5I5UZAM8BnDHTveFhFf3Gwj-a95zxbKu21MWiz3ViFGcABQ2s4nXvSUfRpuVjzABkh3qF6JhG15-g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：Fortinet FortiManager
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Fortinet FortiManager和Fortinet FortiAnalyzer都是美国飞塔（Fortinet）公司的产品。Fortinet FortiManager是一套集中化网络安全管理平台。该平台支持集中管理任意数量的Fortinet设备，并能够将设备分组到不同的管理域（ADOM）进一步简化多设备安全部署与管理。Fortinet FortiAnalyzer是一套集中式网络安全报告解决方案。该产品主要用于收集网络日志数据，并通过报告套件对日志中的安全事件、网络流量、Web内容等进行分析、报告、归档操作。 Fortinet FortiManager 和 Fortinet FortiAnalyzer fgfmsd 守护进程中存在资源管理错误漏洞，该漏洞可能允许未经身份验证的远程攻击者通过向目标设备的 fgfm 端口发送特制的请求来以 root 身份执行未经授权的代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2020-22212
- https://avd.aliyun.com/detail?id=AVD-2024-32116
- https://cve.imfht.com/?product=Fortinet+FortiAnalyzer&page=2
- https://www.anquanke.com/post/id/301288
- https://cve.circl.lu/cve/CVE-2019-17657
- https://xhnic.cumt.edu.cn/38/ea/c20548a604394/page.htm
- https://www.tenablecloud.cn/plugins/nessus/301715
- https://www.secrss.com/articles/71624
- https://www.hkcert.org/tc/security-bulletin/fortinet-products-multiple-vulnerabilities_20260312
- https://www.nsfocus.net/vulndb/113099
- https://it.ruc.edu.cn/wlaq/6ef72ef1464d44fdac239768f26df3fb.htm
- https://cert.360.cn/warning/detail?id=1771e3889542ed771aaf730b92961c6e
- https://www.fortiguard.com/psirt/FG-IR-24-423
- https://thehackernews.com/2024/10/fortinet-warns-of-critical.html
- https://app.opencve.io/cve/?product=fortianalyzer&vendor=fortinet
- https://fortiguard.fortinet.com/psirt/FG-IR-24-127
- https://www.rescana.com/post/critical-fortinet-vulnerabilities-exposed-risks-to-fortianalyzer-fortimanager-fortios-and-fortis
