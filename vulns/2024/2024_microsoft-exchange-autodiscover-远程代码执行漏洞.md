---
title: Microsoft Exchange Autodiscover 远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: microsoft
product: Microsoft Exchange
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DrfQ_4dYX3L5Rzq9A78U9PlxcUW2rzMg36uyLw5Gj6dOsIrCHSzrL6lRhWTaPcw1ILV9RshLv05EbjA7tyfMtfEeJD7V84VGjtb37EWx6NPPwU4
references:
- https://www.fortinet.com/blog/threat-research/microsoft-exchange-zero-day-vulnerability-updates
- https://www.sentinelone.com/vulnerability-database/cve-2022-41082/
- https://www.picussecurity.com/resource/blog/proxynotshellcve-2022-41040-and-cve-2022-41082-exploits-explained
- https://www.kb.cert.org/vuls/id/915563
- https://www.secrss.com/articles/47582
- https://www.cc.ntu.edu.tw/chinese/cert/cert20221012.asp
- https://research.splunk.com/web/d436f9e7-0ee7-4a47-864b-6dea2c4e2752/
- https://www.blumira.com/blog/zero-day-vulnerabilities-found-in-microsoft-exchange
- https://support.microsoft.com/en-us/topic/description-of-security-update-1-for-exchange-server-2019-march-12-2024-kb5036401-9160baeb-6306-4384-a5c9-94b0a18cba8e
- https://www.geekby.site/2021/10/exchange%E7%9B%B8%E5%85%B3%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://www.fortiguard.com/encyclopedia/ips/50584
- https://www.reddit.com/r/msp/comments/zt04qb/critical_vulnerability_microsoft_exchange_remote/
---

# Microsoft Exchange Autodiscover 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DrfQ_4dYX3L5Rzq9A78U9PlxcUW2rzMg36uyLw5Gj6dOsIrCHSzrL6lRhWTaPcw1ILV9RshLv05EbjA7tyfMtfEeJD7V84VGjtb37EWx6NPPwU4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Microsoft Exchange
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Microsoft Exchange Autodiscover 中存在多个远程代码执行漏洞，该漏洞是由于Exchange组件对用户发送的数据验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.fortinet.com/blog/threat-research/microsoft-exchange-zero-day-vulnerability-updates
- https://www.sentinelone.com/vulnerability-database/cve-2022-41082/
- https://www.picussecurity.com/resource/blog/proxynotshellcve-2022-41040-and-cve-2022-41082-exploits-explained
- https://www.kb.cert.org/vuls/id/915563
- https://www.secrss.com/articles/47582
- https://www.cc.ntu.edu.tw/chinese/cert/cert20221012.asp
- https://research.splunk.com/web/d436f9e7-0ee7-4a47-864b-6dea2c4e2752/
- https://www.blumira.com/blog/zero-day-vulnerabilities-found-in-microsoft-exchange
- https://support.microsoft.com/en-us/topic/description-of-security-update-1-for-exchange-server-2019-march-12-2024-kb5036401-9160baeb-6306-4384-a5c9-94b0a18cba8e
- https://www.geekby.site/2021/10/exchange%E7%9B%B8%E5%85%B3%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://www.fortiguard.com/encyclopedia/ips/50584
- https://www.reddit.com/r/msp/comments/zt04qb/critical_vulnerability_microsoft_exchange_remote/
