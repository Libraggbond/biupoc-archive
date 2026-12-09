---
title: 帆软报表 fs_remote_design 目录遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: 帆软
product: 帆软FineReport报表
published: '2024-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BC3UXXe2HH2Q9Qog18_-EEzAaoHsrwNp16j9T49SOUiIR28dpU0AimNVL2svkJVraUEd-7E2hV4Q33yapLUDV6rYC9ZLA83j0vk_
references:
- https://www.secevery.com/toBugInfo?id=1862102871464263681
- https://ask.csdn.net/questions/8965760
- https://mdr.skyeye.qianxin.com/forum/share/2390
- https://idocdown.com/app/articles/blogs/detail/2163
- https://disk.scan.cm/All_wiki/%E5%90%84%E7%B1%BB%E6%8A%80%E6%9C%AF%E6%96%87%E7%8C%AE%2B%E5%90%AB%E9%9B%B6%E7%BB%842021-07%E6%9C%88%E5%89%8D%E6%89%80%E6%9C%89%E6%96%87%E7%AB%A0Markdown%E7%89%88/library/003-%E6%BC%8F%E6%B4%9E%E7%9B%B8%E5%85%B3/163-FineReport/001-FineReport%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md?hash=zE0KEPGJ
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/FineReportAudit.md
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/Web%E5%AE%89%E5%85%A8/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8%20v8.0%20-%209.0%20%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8%20v8.0%20-%209.0%20%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md?hash=zE0KEPGJ
---

# 帆软报表 fs_remote_design 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BC3UXXe2HH2Q9Qog18_-EEzAaoHsrwNp16j9T49SOUiIR28dpU0AimNVL2svkJVraUEd-7E2hV4Q33yapLUDV6rYC9ZLA83j0vk_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：帆软FineReport报表
- **收录日期**：2024-11-28
- **PoC 状态**：Not yet public

## 描述

目录遍历漏洞，也称为路径遍历，是一种安全漏洞，攻击者通过修改文件路径参数来访问系统上不允许的文件和目录。这种漏洞通常发生在应用程序没有正确验证文件路径或用户输入的情况下，攻击者可以利用特定的路径遍历字符（如'..'或'/'）来绕过正常的访问控制，读取、修改或删除敏感文件，甚至可能获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1862102871464263681
- https://ask.csdn.net/questions/8965760
- https://mdr.skyeye.qianxin.com/forum/share/2390
- https://idocdown.com/app/articles/blogs/detail/2163
- https://disk.scan.cm/All_wiki/%E5%90%84%E7%B1%BB%E6%8A%80%E6%9C%AF%E6%96%87%E7%8C%AE%2B%E5%90%AB%E9%9B%B6%E7%BB%842021-07%E6%9C%88%E5%89%8D%E6%89%80%E6%9C%89%E6%96%87%E7%AB%A0Markdown%E7%89%88/library/003-%E6%BC%8F%E6%B4%9E%E7%9B%B8%E5%85%B3/163-FineReport/001-FineReport%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md?hash=zE0KEPGJ
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/FineReportAudit.md
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/Web%E5%AE%89%E5%85%A8/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8%20v8.0%20-%209.0%20%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8%20v8.0%20-%209.0%20%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md?hash=zE0KEPGJ
