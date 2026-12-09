---
title: HP Diagnostics Server ‘magentservice.exe’远程代码执行漏洞
cve: ''
severity: 严重
type: 缓冲区溢出
vendor: ''
product: HP Diagnostics Server
published: '2013-01-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2GL8KSkckvq1ufvFd7UMIrSQN_Qb9yDktb8PtUjYTYGLGgYGC0AfA1f6AQuz1m8qZy_5aRGSuurPpjaOrTpkY8CO3h7YKEavmYUtc5_FhyjtEqtiu5S4bRVS4PLOog
references:
- https://avd.aliyun.com/detail?id=AVD-2011-4789
- https://www.nsfocus.net/vulndb/20427
- https://www.zerodayinitiative.com/advisories/ZDI-12-016/
- https://www.zerodayinitiative.com/advisories/ZDI-12-162/
- https://nvd.nist.gov/vuln/detail/CVE-2012-3278
- https://www.cvedetails.com/cve/CVE-2011-4789/
- https://www.cve.org/CVERecord?id=CVE-2011-4789
- https://www.rapid7.com/db/modules/exploit/windows/misc/hp_magentservice/
- https://my.saintcorporation.com/cgi-bin/exploit_info/hp_diagnostics_magentservice_packet_parsing
- https://pentest-tools.com/vulnerabilities-exploits/hp-diagnostics-server-magentserviceexe-buffer-overflow-vulnerability_8612
---

# HP Diagnostics Server ‘magentservice.exe’远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2GL8KSkckvq1ufvFd7UMIrSQN_Qb9yDktb8PtUjYTYGLGgYGC0AfA1f6AQuz1m8qZy_5aRGSuurPpjaOrTpkY8CO3h7YKEavmYUtc5_FhyjtEqtiu5S4bRVS4PLOog) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：缓冲区溢出
- **影响产品**：HP Diagnostics Server
- **收录日期**：2013-01-26
- **PoC 状态**：Not yet public

## 描述

HP Diagnostics 可以帮助您在生产前和生产环境下提高应用程序可用性和性能。您可以从最终用户追溯到应用程序组件，并且跨平台服务调用解决最棘手问题。这包括缓慢服务、方法、SQL、内存空间不足错误、线程问题等等。 HP Diagnostics Server 8.x至8.07版本以及9.x至9.21版本中的magentservice.exe中存在基于栈的缓冲区溢出漏洞。通过畸形的消息数据包，远程攻击者利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2011-4789
- https://www.nsfocus.net/vulndb/20427
- https://www.zerodayinitiative.com/advisories/ZDI-12-016/
- https://www.zerodayinitiative.com/advisories/ZDI-12-162/
- https://nvd.nist.gov/vuln/detail/CVE-2012-3278
- https://www.cvedetails.com/cve/CVE-2011-4789/
- https://www.cve.org/CVERecord?id=CVE-2011-4789
- https://www.rapid7.com/db/modules/exploit/windows/misc/hp_magentservice/
- https://my.saintcorporation.com/cgi-bin/exploit_info/hp_diagnostics_magentservice_packet_parsing
- https://pentest-tools.com/vulnerabilities-exploits/hp-diagnostics-server-magentserviceexe-buffer-overflow-vulnerability_8612
