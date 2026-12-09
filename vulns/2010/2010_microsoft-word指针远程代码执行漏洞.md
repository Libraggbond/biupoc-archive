---
title: Microsoft Word指针远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Word
published: '2010-10-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9hPt6ara4NIgIAWJGHGki2BY49x7nOXEFKu78AaK7eQqEXvcsT-1fVUwpy7n8HYySfPzQ90Xv6e5C2q93egyipryndClw88
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/others/Microsoft-Word-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-21716.md
- https://avd.aliyun.com/detail?id=AVD-2026-20948
- https://www.secrss.com/articles/52541
- https://www.picussecurity.com/resource/blog/cve-2023-21716-microsoft-word-remote-code-execution-exploit-explained
- https://www.sentinelone.com/vulnerability-database/cve-2026-33114/
- https://www.sentinelone.com/vulnerability-database/cve-2023-21716/
- https://support.microsoft.com/zh-cn/topic/microsoft-%E5%AE%89%E5%85%A8%E5%85%AC%E5%91%8A-microsoft-word-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-d465fd6c-f7e5-f347-8deb-e554bbdd62c9
- https://blog.nsfocus.net/microsoft-word-cve-2023-21716/
- https://nvd.nist.gov/vuln/detail/CVE-2023-21716
---

# Microsoft Word指针远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9hPt6ara4NIgIAWJGHGki2BY49x7nOXEFKu78AaK7eQqEXvcsT-1fVUwpy7n8HYySfPzQ90Xv6e5C2q93egyipryndClw88) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Word
- **收录日期**：2010-10-14
- **PoC 状态**：Not yet public

## 描述

Microsoft Word是美国微软（Microsoft）公司Office套件中的一款文字处理软件。 Microsoft Word 2002 SP3版本中存在双重释放漏洞。远程攻击者可借助带有特制List Format Override (LFO)记录的Word文档执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/others/Microsoft-Word-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-21716.md
- https://avd.aliyun.com/detail?id=AVD-2026-20948
- https://www.secrss.com/articles/52541
- https://www.picussecurity.com/resource/blog/cve-2023-21716-microsoft-word-remote-code-execution-exploit-explained
- https://www.sentinelone.com/vulnerability-database/cve-2026-33114/
- https://www.sentinelone.com/vulnerability-database/cve-2023-21716/
- https://support.microsoft.com/zh-cn/topic/microsoft-%E5%AE%89%E5%85%A8%E5%85%AC%E5%91%8A-microsoft-word-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-d465fd6c-f7e5-f347-8deb-e554bbdd62c9
- https://blog.nsfocus.net/microsoft-word-cve-2023-21716/
- https://nvd.nist.gov/vuln/detail/CVE-2023-21716
