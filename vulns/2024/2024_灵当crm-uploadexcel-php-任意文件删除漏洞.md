---
title: 灵当CRM UploadExcel.php 任意文件删除漏洞
cve: ''
severity: 高危
type: 文件删除
vendor: 灵当
product: 灵当CRM
published: '2024-12-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DoX-9xIJJWvKpKS4CxxG2ScdnzX-pJBkDTch8oclapvbRW3v15jPbA6VyTngWACBtsqNBT3nIPkA8byz71TSrKMIj_D9MT8EUc2A2u4
references:
- https://www.secevery.com/toBugInfo?id=1864979316427505666
---

# 灵当CRM UploadExcel.php 任意文件删除漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DoX-9xIJJWvKpKS4CxxG2ScdnzX-pJBkDTch8oclapvbRW3v15jPbA6VyTngWACBtsqNBT3nIPkA8byz71TSrKMIj_D9MT8EUc2A2u4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件删除
- **影响产品**：灵当CRM
- **收录日期**：2024-12-06
- **PoC 状态**：Not yet public

## 描述

文件删除漏洞通常发生在应用程序未能正确验证用户请求的合法性时，攻击者可以通过构造特定的请求，诱导应用程序删除关键的数据文件，例如数据库文件、备份文件或配置文件等。这种漏洞可能导致数据永久丢失、系统不稳定或无法正常运行，严重时甚至可能导致整个服务的中断。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1864979316427505666
