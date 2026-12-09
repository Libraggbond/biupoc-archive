---
title: Microsoft Windows 主题文件远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Windows
published: '2013-09-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ikKli8-Gv0qvR3reulIZFpbFIPw6I9SAjeyp2EcJjdH5ndU24ZefixyT9g3ubvoBaogTmRzrZkuUvgYGoNOhJeLCDc1M_aLas9xsWh_S-hwv
references:
- https://support.microsoft.com/zh-cn/topic/ms13-071-windows-theme-%E6%96%87%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2013-%E5%B9%B4-9-%E6%9C%88-10-%E6%97%A5-1cffc4ed-7176-18ab-a59b-e6447fcda929
- https://nic.seu.edu.cn/info/1047/1301.htm
- https://www.secrss.com/articles/58911
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2013/ms13-071
- https://cert.360.cn/warning/detail?id=65041faf22adc884abcd7f4d
- https://nvd.nist.gov/vuln/detail/cve-2023-38146
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2023-38146
- https://nvd.nist.gov/vuln/detail/cve-2018-8413
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2013/ms13-071
- https://www.bleepingcomputer.com/news/security/windows-11-themebleed-rce-bug-gets-proof-of-concept-exploit/
---

# Microsoft Windows 主题文件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ikKli8-Gv0qvR3reulIZFpbFIPw6I9SAjeyp2EcJjdH5ndU24ZefixyT9g3ubvoBaogTmRzrZkuUvgYGoNOhJeLCDc1M_aLas9xsWh_S-hwv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Windows
- **收录日期**：2013-09-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。 Microsoft Windows版本处理某些特制Windows主题文件的方式中存在一个远程执行代码漏洞。如果攻击者诱使用户应用特制的Windows主题，则此漏洞可能允许攻击者执行任意代码。攻击者可随后安装程序；查看、更改或删除数据；或者创建拥有完全用户权限的新帐户。以下产品版本受到影响：Microsoft Windows XP SP2和SP3，Windows Server 2003 SP2，Windows Vista SP2，Windows Server 2008 SP2。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.microsoft.com/zh-cn/topic/ms13-071-windows-theme-%E6%96%87%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2013-%E5%B9%B4-9-%E6%9C%88-10-%E6%97%A5-1cffc4ed-7176-18ab-a59b-e6447fcda929
- https://nic.seu.edu.cn/info/1047/1301.htm
- https://www.secrss.com/articles/58911
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2013/ms13-071
- https://cert.360.cn/warning/detail?id=65041faf22adc884abcd7f4d
- https://nvd.nist.gov/vuln/detail/cve-2023-38146
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2023-38146
- https://nvd.nist.gov/vuln/detail/cve-2018-8413
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2013/ms13-071
- https://www.bleepingcomputer.com/news/security/windows-11-themebleed-rce-bug-gets-proof-of-concept-exploit/
