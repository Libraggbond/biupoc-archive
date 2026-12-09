---
title: Chat2DB 弱口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: ''
product: Chat2DB
published: '2024-12-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wJEBYxMQpd-ceVF9DCzy_aFvxA4w0MF6CGbJWDafTXauzceT-4mfpMzg102KHyOC
references:
- https://www.secevery.com/toBugInfo?id=1864163944380022786
---

# Chat2DB 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wJEBYxMQpd-ceVF9DCzy_aFvxA4w0MF6CGbJWDafTXauzceT-4mfpMzg102KHyOC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Chat2DB
- **收录日期**：2024-12-04
- **PoC 状态**：Not yet public

## 描述

chat2db中默认使用了硬编码的账号chat2db，密码chat2db，当攻击者使用默认密码进入后台后，可控制数据库连接串进一步深入利用，甚至实现远程代码执行控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1864163944380022786
