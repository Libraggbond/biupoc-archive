---
title: 用友时空KSOA PreviewKPQT SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友时空KSOA
published: '2024-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5ikxmgshEgTgyuTB-pmwVjdMv-ZAdpXTxmpCEVuMnRJlc9Jffrb8R-2eMPlsVWIJPE8kCIthATYZ_T67HRyFp_0IIc8eyPY
references:
- https://stack.chaitin.com/vuldb/detail/3a46e895-b3c5-4eeb-bf53-e33550c12e0f
---

# 用友时空KSOA PreviewKPQT SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5ikxmgshEgTgyuTB-pmwVjdMv-ZAdpXTxmpCEVuMnRJlc9Jffrb8R-2eMPlsVWIJPE8kCIthATYZ_T67HRyFp_0IIc8eyPY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友时空KSOA
- **收录日期**：2024-07-25
- **PoC 状态**：Not yet public

## 描述

用友时空KSOA存在SQL注入漏洞。该漏洞出现在KPQT模块的PreviewKPQT.jsp文件中，攻击者可以通过在KPQTID参数中注入恶意SQL代码来操纵数据库。在攻击者成功利用此漏洞后，可以执行任意SQL命令，从而读取、修改或删除数据库中的敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/3a46e895-b3c5-4eeb-bf53-e33550c12e0f
