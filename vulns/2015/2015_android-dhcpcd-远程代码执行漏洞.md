---
title: Android dhcpcd 远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Android dhcpcd
published: '2015-07-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kk9yGbyIsZcNEpvs3oWbkkuGkhrffbhWe1Ek2x_inTurEFia7grIpkek4M_pLlUUovdlqStwuOasAXvzxoSazVjA
references:
- https://cve.imfht.com/detail/CVE-2014-7912
- https://www.zerodayinitiative.com/advisories/ZDI-15-093/
- https://source.android.com/docs/security/bulletin/2016-04-02
- https://androidvulnerabilities.org/by/version/4.4.4
- https://lwn.net/Articles/503365/
- https://www.tenable.com/plugins/nessus/90554
---

# Android dhcpcd 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kk9yGbyIsZcNEpvs3oWbkkuGkhrffbhWe1Ek2x_inTurEFia7grIpkek4M_pLlUUovdlqStwuOasAXvzxoSazVjA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Android dhcpcd
- **收录日期**：2015-07-30
- **PoC 状态**：Not yet public

## 描述

Google Chrome是美国谷歌（Google）公司开发的一款Web浏览器。Android是美国谷歌（Google）公司和开放手持设备联盟（简称OHA）共同开发的一套以Linux为基础的开源操作系统。dhcpcd是一套兼容RFC2131和RFC1541的DHCP客户端守护程序，它用于自动配置IPv4网络。 Android 5.1之前版本中使用的dhcpcd 6.2.0之前版本和5.x版本的dhcp.c文件中的‘get_option’函数存在安全漏洞，该漏洞源于程序没有匹配长度字段和数据量。远程DHCP服务器端攻击者可借助DHCPACK消息中较长的选项长度值利用该漏洞执行任意代码或造成拒绝服务（内存损坏)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2014-7912
- https://www.zerodayinitiative.com/advisories/ZDI-15-093/
- https://source.android.com/docs/security/bulletin/2016-04-02
- https://androidvulnerabilities.org/by/version/4.4.4
- https://lwn.net/Articles/503365/
- https://www.tenable.com/plugins/nessus/90554
