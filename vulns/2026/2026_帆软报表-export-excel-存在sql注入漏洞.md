---
title: 帆软报表 export/excel 存在SQL注入漏洞
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: 帆软
product: 帆软报表export excel
published: '2026-01-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bWH6MbgqiPZMnEzo2H88zBp4IPPYkvkMY82h6CLibD4t6ZMcxp54GF6i5nO8f_uoX5UvFN5ObSGBTBUr6uA2zvE_0zNTX9DiEuw
references:
- https://help.fanruan.com/finereport/doc-view-4833.html
- https://www.cnblogs.com/Domren/articles/19505536
- https://zhuanlan.zhihu.com/p/1984679882719008353
- https://www.reddit.com/r/websecurityresearch/comments/1pvx5mi/%E5%B8%86%E8%BD%AFexportexcel_sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90%E5%8F%8A%E5%A4%8D%E7%8E%B0_analysis_and/
- https://github.com/Sec-Fork/POC-20241008/blob/main/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8/%E5%B8%86%E8%BD%AF%E7%B3%BB%E7%BB%9FReportServer%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%AF%BC%E8%87%B4RCE.md
- https://github.com/ibaiw/2024Hvv/blob/main/%E5%B8%86%E8%BD%AFFineReport%E6%8A%A5%E8%A1%A8%20ReportServer%20SQL%E6%B3%A8%E5%85%A5getshell.md
- https://www.oscs1024.com/hd/MPS-rsdq-bj4m
- https://cn-sec.com/archives/3008988.html
- https://cloud.tencent.com/developer/article/2443297
- https://www.oschina.net/news/303541
---

# 帆软报表 export/excel 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bWH6MbgqiPZMnEzo2H88zBp4IPPYkvkMY82h6CLibD4t6ZMcxp54GF6i5nO8f_uoX5UvFN5ObSGBTBUr6uA2zvE_0zNTX9DiEuw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：帆软报表export excel
- **收录日期**：2026-01-07
- **PoC 状态**：Not yet public

## 描述

帆软报表 export/excel 存在SQL注入漏洞，攻击者可以利用该漏洞写入恶意代码，进而控制整个服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://help.fanruan.com/finereport/doc-view-4833.html
- https://www.cnblogs.com/Domren/articles/19505536
- https://zhuanlan.zhihu.com/p/1984679882719008353
- https://www.reddit.com/r/websecurityresearch/comments/1pvx5mi/%E5%B8%86%E8%BD%AFexportexcel_sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90%E5%8F%8A%E5%A4%8D%E7%8E%B0_analysis_and/
- https://github.com/Sec-Fork/POC-20241008/blob/main/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8/%E5%B8%86%E8%BD%AF%E7%B3%BB%E7%BB%9FReportServer%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%AF%BC%E8%87%B4RCE.md
- https://github.com/ibaiw/2024Hvv/blob/main/%E5%B8%86%E8%BD%AFFineReport%E6%8A%A5%E8%A1%A8%20ReportServer%20SQL%E6%B3%A8%E5%85%A5getshell.md
- https://www.oscs1024.com/hd/MPS-rsdq-bj4m
- https://cn-sec.com/archives/3008988.html
- https://cloud.tencent.com/developer/article/2443297
- https://www.oschina.net/news/303541
