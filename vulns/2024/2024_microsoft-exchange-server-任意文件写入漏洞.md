---
title: Microsoft Exchange Server 任意文件写入漏洞
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Microsoft Exchange Server
published: '2024-02-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SFOV0ICT5haUHlDLAG8KieksVCzATYRKSoXDMrF8eCeXPBXCbf_oktlCu0v0yEg00BMXokTjN9U0RIVwaFub88gkijYVVLvGgMp3ZqQ
references:
- https://www.cert.org.cn/publish/main/9/2021/20210309132228442162114/20210309132228442162114_.html
- https://www.ruijie.com.cn/cp/xw-cp-aq/86888
- https://www.cnblogs.com/xiaozi/p/14481595.html
- https://zhuanlan.zhihu.com/p/405273504
- https://www.geekby.site/2021/10/exchange%E7%9B%B8%E5%85%B3%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://blog.csdn.net/qq_41874930/article/details/120037619
- https://support.microsoft.com/zh-cn/topic/microsoft-exchange-server-2016-%E4%B8%AD%E7%AF%A1%E6%94%B9%E6%BC%8F%E6%B4%9E%E7%9A%84%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0%E8%AF%B4%E6%98%8E-2018-%E5%B9%B4-12-%E6%9C%88-11-%E6%97%A5-544aad8a-df03-4e1d-49fc-dfd19c1ca617
- https://www.nics.nat.gov.tw/core_business/information-security_information_sharing/Vulnerability_Alerts/810fb278-7612-4c3e-8af1-6451ff532496/
- https://www.twcert.org.tw/tw/cp-169-10447-4a433-1.html
- https://www.cc.ntu.edu.tw/chinese/cert/cert20221012.asp
- https://blog.gm7.org/docs/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/%E5%86%85%E7%BD%91%E6%B8%97%E9%80%8F/%E6%A8%AA%E5%90%91%E7%A7%BB%E5%8A%A8/exchange%E7%9B%B8%E5%85%B3%E6%BC%8F%E6%B4%9E
- https://www.nsfocus.com.cn/html/2020/39_0917/973.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/others/Microsoft-Exchange-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C-CVE-2021-27065-26857-26858.md
- https://www.sentinelone.com/vulnerability-database/cve-2021-26858/
- https://its.ny.gov/2021-030
- https://www.microsoft.com/en-us/security/blog/2021/03/02/hafnium-targeting-exchange-servers/
- https://www.rescana.com/post/critical-analysis-of-cve-2021-27065-mitigating-remote-code-execution-vulnerability-in-microsoft-exc
- https://www.rapid7.com/blog/post/2021/03/26/metasploit-wrap-up-104/
- https://www.acunetix.com/vulnerabilities/web/microsoft-exchange-server-server-side-request-forgery-ssrf-vulnerability/
- https://www.zerodayinitiative.com/advisories/ZDI-21-819/
- https://threatprotect.qualys.com/2021/03/03/microsoft-exchange-server-remote-code-execution-vulnerabilities-4-zero-days-cve-2021-26855-cve-2021-26857-cve-2021-26858-cve-2021-27065/
- https://www.sentinelone.com/vulnerability-database/cve-2021-27065/
- https://proxylogon.com/
- https://www.morphisec.com/blog/how-to-protect-yourself-from-the-microsoft-exchange-vulnerabilities/
- https://attackerkb.com/topics/eIPBftle3R/cve-2021-26855
- https://nvd.nist.gov/vuln/detail/CVE-2021-26855
- https://www.cve.org/CVERecord?id=CVE-2021-26855
---

# Microsoft Exchange Server 任意文件写入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SFOV0ICT5haUHlDLAG8KieksVCzATYRKSoXDMrF8eCeXPBXCbf_oktlCu0v0yEg00BMXokTjN9U0RIVwaFub88gkijYVVLvGgMp3ZqQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Microsoft Exchange Server
- **收录日期**：2024-02-07
- **PoC 状态**：Not yet public

## 描述

No description available.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cert.org.cn/publish/main/9/2021/20210309132228442162114/20210309132228442162114_.html
- https://www.ruijie.com.cn/cp/xw-cp-aq/86888
- https://www.cnblogs.com/xiaozi/p/14481595.html
- https://zhuanlan.zhihu.com/p/405273504
- https://www.geekby.site/2021/10/exchange%E7%9B%B8%E5%85%B3%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://blog.csdn.net/qq_41874930/article/details/120037619
- https://support.microsoft.com/zh-cn/topic/microsoft-exchange-server-2016-%E4%B8%AD%E7%AF%A1%E6%94%B9%E6%BC%8F%E6%B4%9E%E7%9A%84%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0%E8%AF%B4%E6%98%8E-2018-%E5%B9%B4-12-%E6%9C%88-11-%E6%97%A5-544aad8a-df03-4e1d-49fc-dfd19c1ca617
- https://www.nics.nat.gov.tw/core_business/information-security_information_sharing/Vulnerability_Alerts/810fb278-7612-4c3e-8af1-6451ff532496/
- https://www.twcert.org.tw/tw/cp-169-10447-4a433-1.html
- https://www.cc.ntu.edu.tw/chinese/cert/cert20221012.asp
- https://blog.gm7.org/docs/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/%E5%86%85%E7%BD%91%E6%B8%97%E9%80%8F/%E6%A8%AA%E5%90%91%E7%A7%BB%E5%8A%A8/exchange%E7%9B%B8%E5%85%B3%E6%BC%8F%E6%B4%9E
- https://www.nsfocus.com.cn/html/2020/39_0917/973.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/others/Microsoft-Exchange-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C-CVE-2021-27065-26857-26858.md
- https://www.sentinelone.com/vulnerability-database/cve-2021-26858/
- https://its.ny.gov/2021-030
- https://www.microsoft.com/en-us/security/blog/2021/03/02/hafnium-targeting-exchange-servers/
- https://www.rescana.com/post/critical-analysis-of-cve-2021-27065-mitigating-remote-code-execution-vulnerability-in-microsoft-exc
- https://www.rapid7.com/blog/post/2021/03/26/metasploit-wrap-up-104/
- https://www.acunetix.com/vulnerabilities/web/microsoft-exchange-server-server-side-request-forgery-ssrf-vulnerability/
- https://www.zerodayinitiative.com/advisories/ZDI-21-819/
- https://threatprotect.qualys.com/2021/03/03/microsoft-exchange-server-remote-code-execution-vulnerabilities-4-zero-days-cve-2021-26855-cve-2021-26857-cve-2021-26858-cve-2021-27065/
- https://www.sentinelone.com/vulnerability-database/cve-2021-27065/
- https://proxylogon.com/
- https://www.morphisec.com/blog/how-to-protect-yourself-from-the-microsoft-exchange-vulnerabilities/
- https://attackerkb.com/topics/eIPBftle3R/cve-2021-26855
- https://nvd.nist.gov/vuln/detail/CVE-2021-26855
- https://www.cve.org/CVERecord?id=CVE-2021-26855
