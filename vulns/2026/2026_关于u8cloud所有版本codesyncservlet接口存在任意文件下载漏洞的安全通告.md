---
title: 关于U8cloud所有版本CodeSyncServlet接口存在任意文件下载漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: ''
published: '2026-09-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UBwJ28-e1OqpHNdQTCy3_Db_8rsUbXY0xU7exLPRN4lEOTXo9u_uiglWviCkmA78QPc6xlKME-w_V11yWTlspNQ7nxHhJFA9D5up9EzYTLVeLmzifxrHacubqmO0DmrL5cbkMUdU8Sf0KXCFgomv7CtHQ6yrdA
references:
- https://security.yonyou.com/#/noticeInfo?id=
---

# 关于U8cloud所有版本CodeSyncServlet接口存在任意文件下载漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UBwJ28-e1OqpHNdQTCy3_Db_8rsUbXY0xU7exLPRN4lEOTXo9u_uiglWviCkmA78QPc6xlKME-w_V11yWTlspNQ7nxHhJFA9D5up9EzYTLVeLmzifxrHacubqmO0DmrL5cbkMUdU8Sf0KXCFgomv7CtHQ6yrdA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **收录日期**：2026-09-08
- **PoC 状态**：Not yet public

## 描述

应用在处理文件下载请求时，未对用户传入的文件路径参数进行充分校验或过滤，导致攻击者可以通过构造参数下载服务器上本不应被访问的任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.yonyou.com/#/noticeInfo?id=
