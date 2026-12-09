---
title: Openfire PluginServlet 存在任意文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: igniterealtime
product: Openfire
published: '2019-10-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/v4z3IXBW-SkSX9q0hnkJunAdTMq9m6AoRtM-kCOry4wcT-mKPZSlyqYncVOoC2h1BErBv2dyNqCFuqOwX_JNmT8l7XM3obbI9eSdiT-AObc
references:
- https://nvd.nist.gov/vuln/detail/CVE-2019-18393
- https://stack.chaitin.com/vuldb/detail/b9fb8ee7-d95f-4fb2-8c26-07e53e615c3f
- https://avd.aliyun.com/detail?id=AVD-2019-18393
- https://qkl.seebug.org/vuldb/ssvid-98329
- https://zhuanlan.zhihu.com/p/396879508
- https://www.cnblogs.com/potatso/p/archive/2020/08/05
- https://swarm.ptsecurity.com/openfire-admin-console/
- https://threatprotect.qualys.com/2020/08/24/multiple-vulnerabilities-in-openfire-admin-console/
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=33579
- https://advisories.gitlab.com/maven/org.igniterealtime.openfire/parent/CVE-2019-18393/
- https://www.miggo.io/vulnerability-database/cve/CVE-2019-18393
---

# Openfire PluginServlet 存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v4z3IXBW-SkSX9q0hnkJunAdTMq9m6AoRtM-kCOry4wcT-mKPZSlyqYncVOoC2h1BErBv2dyNqCFuqOwX_JNmT8l7XM3obbI9eSdiT-AObc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：Openfire
- **收录日期**：2019-10-24
- **PoC 状态**：Not yet public

## 描述

Ignite Realtime Openfire是Ignite Realtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 Ignite Realtime Openfire 4.4.2及之前版本中的PluginServlet.java文件存在路径遍历漏洞。该漏洞源于网络系统或产品未能正确地过滤资源或文件路径中的特殊元素。攻击者可利用该漏洞访问受限目录之外的位置。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2019-18393
- https://stack.chaitin.com/vuldb/detail/b9fb8ee7-d95f-4fb2-8c26-07e53e615c3f
- https://avd.aliyun.com/detail?id=AVD-2019-18393
- https://qkl.seebug.org/vuldb/ssvid-98329
- https://zhuanlan.zhihu.com/p/396879508
- https://www.cnblogs.com/potatso/p/archive/2020/08/05
- https://swarm.ptsecurity.com/openfire-admin-console/
- https://threatprotect.qualys.com/2020/08/24/multiple-vulnerabilities-in-openfire-admin-console/
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=33579
- https://advisories.gitlab.com/maven/org.igniterealtime.openfire/parent/CVE-2019-18393/
- https://www.miggo.io/vulnerability-database/cve/CVE-2019-18393
