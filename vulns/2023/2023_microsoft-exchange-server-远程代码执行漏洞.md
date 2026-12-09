---
title: Microsoft Exchange Server 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: microsoft
product: Microsoft Exchange Server
published: '2023-08-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/msYHJ_eUME-xHVeHOXb5XlYNBpVuiAQjEaj7fxTZqaPVHfaf6g5B_zweNYwN-7zIJ9LTtWbYHLdf2ru5ckH_CpxADyz20yLjh7xP8YE
references:
- https://github.com/hktalent/MyDocs/blob/main/CVE-2020-0688-Microsoft-Exchange-Server%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://research.qianxin.com/archives/1374
- https://itsc.nju.edu.cn/4a/08/c41947a608776/page.htm
- https://www.secrss.com/articles/47582
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/others/Microsoft-Exchange-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C-CVE-2021-27065-26857-26858.md
- https://xjzx.ccit.edu.cn/info/1013/2095.htm
- https://fdlucifer.github.io/2020/10/12/cve-2020-0688/
- https://www.anquanke.com/post/id/199917
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2020-0688
- https://www.thezdi.com/blog/2020/2/24/cve-2020-0688-remote-code-execution-on-microsoft-exchange-server-through-fixed-cryptographic-keys
- https://www.sentinelone.com/vulnerability-database/cve-2023-36439/
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2023-36745
---

# Microsoft Exchange Server 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/msYHJ_eUME-xHVeHOXb5XlYNBpVuiAQjEaj7fxTZqaPVHfaf6g5B_zweNYwN-7zIJ9LTtWbYHLdf2ru5ckH_CpxADyz20yLjh7xP8YE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Exchange Server
- **收录日期**：2023-08-09
- **PoC 状态**：Not yet public

## 描述

Microsoft Exchange Server是美国微软（Microsoft）公司的一套电子邮件服务程序。它提供邮件存取、储存、转发，语音邮件，邮件过滤筛选等功能。 Microsoft Exchange Server存在安全漏洞。攻击者利用该漏洞可以远程执行代码。以下产品和版本受到影响：Microsoft Exchange Server 2019 Cumulative Update 13,Microsoft Exchange Server 2016 Cumulative Update 23,Microsoft Exchange Server 2019 Cumulative Update 12。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/hktalent/MyDocs/blob/main/CVE-2020-0688-Microsoft-Exchange-Server%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://research.qianxin.com/archives/1374
- https://itsc.nju.edu.cn/4a/08/c41947a608776/page.htm
- https://www.secrss.com/articles/47582
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/others/Microsoft-Exchange-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C-CVE-2021-27065-26857-26858.md
- https://xjzx.ccit.edu.cn/info/1013/2095.htm
- https://fdlucifer.github.io/2020/10/12/cve-2020-0688/
- https://www.anquanke.com/post/id/199917
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2020-0688
- https://www.thezdi.com/blog/2020/2/24/cve-2020-0688-remote-code-execution-on-microsoft-exchange-server-through-fixed-cryptographic-keys
- https://www.sentinelone.com/vulnerability-database/cve-2023-36439/
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2023-36745
