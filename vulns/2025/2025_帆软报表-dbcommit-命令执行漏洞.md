---
title: 帆软报表 dbcommit 命令执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: 帆软
product: 帆软FineReport报表
published: '2025-07-25 14:10:55'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XvJe6bSWYIR2CHgpzngws2z2TLOdrflctBuhI8JBDk5a1yyjr2zs1EsF6IWm979v4Q25vEpq25eTXHGoobmbJ9bFlQ
references:
- https://help.fanruan.com/finereport/edition-view-64033-0.html
- https://github.com/Threekiii/Awesome-POC
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8-channel-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2443297
- https://cn-sec.com/archives/3008988.html
- https://github.com/zan8in/wy876-POC/blob/main/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8/%E5%B8%86%E8%BD%AF%E7%B3%BB%E7%BB%9FReportServer%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%AF%BC%E8%87%B4RCE.md
- https://blog.csdn.net/baidu_25299117/article/details/141258423
---

# 帆软报表 dbcommit 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XvJe6bSWYIR2CHgpzngws2z2TLOdrflctBuhI8JBDk5a1yyjr2zs1EsF6IWm979v4Q25vEpq25eTXHGoobmbJ9bFlQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：帆软FineReport报表
- **收录日期**：2025-07-25 14:10:55
- **PoC 状态**：Not yet public

## 描述

帆软报表V9存在 dbcommit 命令执行漏洞，攻击者可以利用这个漏洞发送精心构造的请求，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://help.fanruan.com/finereport/edition-view-64033-0.html
- https://github.com/Threekiii/Awesome-POC
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8-channel-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2443297
- https://cn-sec.com/archives/3008988.html
- https://github.com/zan8in/wy876-POC/blob/main/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8/%E5%B8%86%E8%BD%AF%E7%B3%BB%E7%BB%9FReportServer%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%AF%BC%E8%87%B4RCE.md
- https://blog.csdn.net/baidu_25299117/article/details/141258423
