---
title: Microsoft Internet Explorer Telnet URI处理器远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Internet Explorer
published: '2011-08-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5LM-j2tcumP_PN57Nx8D62OY2oJnxnAI0VwIry6qxfWlybiFTh5em3wVHydsugp6EWdnMLdLicx9Au3iVSxf9z3lcbOjfIuZSIWxbJWdoQ3JR9g_OBcnsvu502zP93VP
references:
- https://nvd.nist.gov/vuln/detail/CVE-2011-1961
- https://www.cvedetails.com/cve/CVE-2011-1961/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-057
- https://www.exploit-db.com/exploits/33552
- https://support.microsoft.com/zh-cn/topic/ms15-002-windows-telnet-%E6%9C%8D%E5%8A%A1%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%AF%BC%E8%87%B4%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-1-%E6%9C%88-13-%E6%97%A5-7d867e58-4226-393f-84be-0fc730620037
---

# Microsoft Internet Explorer Telnet URI处理器远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5LM-j2tcumP_PN57Nx8D62OY2oJnxnAI0VwIry6qxfWlybiFTh5em3wVHydsugp6EWdnMLdLicx9Au3iVSxf9z3lcbOjfIuZSIWxbJWdoQ3JR9g_OBcnsvu502zP93VP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Internet Explorer
- **收录日期**：2011-08-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Internet Explorer是美国微软（Microsoft）公司发布的Windows操作系统中默认捆绑的Web浏览器。 Microsoft Internet Explorer 6至9版本中的telnet URI处理器不能正确启动处理器应用程序。远程攻击者可借助特制的web站点执行任意程序。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2011-1961
- https://www.cvedetails.com/cve/CVE-2011-1961/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-057
- https://www.exploit-db.com/exploits/33552
- https://support.microsoft.com/zh-cn/topic/ms15-002-windows-telnet-%E6%9C%8D%E5%8A%A1%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%AF%BC%E8%87%B4%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-1-%E6%9C%88-13-%E6%97%A5-7d867e58-4226-393f-84be-0fc730620037
