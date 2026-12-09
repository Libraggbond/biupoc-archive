---
title: BusyBox udhcpc远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: BusyBox udhcpc
published: '2012-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IMe2JQYhWy5PRPyajQhK-Lw_Vr0jacJhthNYEUVn6d6G4mBUVHWVZFOeon-sGBsVyGIT7VTm4_66on3ZBMZpygw
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2011-5565
- https://avd.aliyun.com/detail?id=AVD-2016-2148
- https://my.f5.com/manage/s/article/K000156994
- https://www.axis.com/dam/public/bf/00/1f/security-advisory-busyboxdhcp-en-US-109552.pdf
- https://nvd.nist.gov/vuln/detail/cve-2016-2148
- https://vigilance.fr/vulnerability/BusyBox-udhcpc-shell-command-injection-10868
- https://nvd.nist.gov/vuln/detail/cve-2016-2147
- https://github.com/advisories/GHSA-4fjg-vv5f-pmrp
- https://nvd.nist.gov/vuln/detail/cve-2018-20679
- https://busybox.net/news.html
---

# BusyBox udhcpc远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IMe2JQYhWy5PRPyajQhK-Lw_Vr0jacJhthNYEUVn6d6G4mBUVHWVZFOeon-sGBsVyGIT7VTm4_66on3ZBMZpygw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：BusyBox udhcpc
- **收录日期**：2012-07-04
- **PoC 状态**：Not yet public

## 描述

BusyBox是乌克兰软件开发者Denis Vlasenko所负责维护的一套包含了多个linux命令和工具的应用程序。BusyBox 1.20.0之前版本中的DHCP客户端（udhcpc）没有从DHCP服务器响应中正确转义某些shell元字符，导致存在代码执行漏洞。远程攻击者可通过欺骗DHCP服务器以超级用户权限执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2011-5565
- https://avd.aliyun.com/detail?id=AVD-2016-2148
- https://my.f5.com/manage/s/article/K000156994
- https://www.axis.com/dam/public/bf/00/1f/security-advisory-busyboxdhcp-en-US-109552.pdf
- https://nvd.nist.gov/vuln/detail/cve-2016-2148
- https://vigilance.fr/vulnerability/BusyBox-udhcpc-shell-command-injection-10868
- https://nvd.nist.gov/vuln/detail/cve-2016-2147
- https://github.com/advisories/GHSA-4fjg-vv5f-pmrp
- https://nvd.nist.gov/vuln/detail/cve-2018-20679
- https://busybox.net/news.html
