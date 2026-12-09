---
title: Microsoft Internet Explorer VML样式远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Internet Explorer
published: '2012-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CiednIUjXZpy8D3ymVEVV2e1nKu38wH2N01io35ZJK21v6_wwns2NshRXZYQA7oDF4DCI0_0Oe8NFLnPzNW0i47TC8ApauMWp08PCIJXgDm-hVUWs8xZtg
references:
- https://www.cnvd.org.cn/patchInfo/show/15693
- https://exchange.xforce.ibmcloud.com/vulnerabilities/74383
- https://www.cisa.gov/news-events/alerts/2006/09/19/microsoft-internet-explorer-vml-buffer-overflow
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2013/ms13-010
- https://www.exploit-db.com/exploits/16597
- https://nvd.nist.gov/vuln/detail/CVE-2011-1266
- https://www.zerodayinitiative.com/advisories/ZDI-13-102/
- https://www.cve.org/CVERecord?id=CVE-2012-0172
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2012/ms12-023
---

# Microsoft Internet Explorer VML样式远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CiednIUjXZpy8D3ymVEVV2e1nKu38wH2N01io35ZJK21v6_wwns2NshRXZYQA7oDF4DCI0_0Oe8NFLnPzNW0i47TC8ApauMWp08PCIJXgDm-hVUWs8xZtg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Internet Explorer
- **收录日期**：2012-04-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Internet Explorer是美国微软（Microsoft）公司发布的Windows操作系统中默认捆绑的Web浏览器。 Microsoft Internet Explorer 6至8版本中存在漏洞，该漏洞源于未正确处理内存中的对象。远程攻击者可通过访问已删除的对象执行任意代码，也称“VML样式远程代码执行漏洞”。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/patchInfo/show/15693
- https://exchange.xforce.ibmcloud.com/vulnerabilities/74383
- https://www.cisa.gov/news-events/alerts/2006/09/19/microsoft-internet-explorer-vml-buffer-overflow
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2013/ms13-010
- https://www.exploit-db.com/exploits/16597
- https://nvd.nist.gov/vuln/detail/CVE-2011-1266
- https://www.zerodayinitiative.com/advisories/ZDI-13-102/
- https://www.cve.org/CVERecord?id=CVE-2012-0172
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2012/ms12-023
