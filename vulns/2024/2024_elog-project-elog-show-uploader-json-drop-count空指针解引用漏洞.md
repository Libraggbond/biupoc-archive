---
title: ELOG Project ELOG show_uploader_json drop-count空指针解引用漏洞
cve: ''
severity: 中危
type: Dos
vendor: ''
product: ELOG
published: '2024-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0JPBaSgFY-6gZN4xbBzTWPblci1pI2yqSDCJGOYCARGXzKFemjH37PvLYYKPoTi08WcYA3JlQdViAG37IwdVAKoIUZP7IHXnrysY6NCvGx8acC3jZkvoDJL_YSFAUDw
references: []
---

# ELOG Project ELOG show_uploader_json drop-count空指针解引用漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0JPBaSgFY-6gZN4xbBzTWPblci1pI2yqSDCJGOYCARGXzKFemjH37PvLYYKPoTi08WcYA3JlQdViAG37IwdVAKoIUZP7IHXnrysY6NCvGx8acC3jZkvoDJL_YSFAUDw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dos
- **影响产品**：ELOG
- **收录日期**：2024-04-03
- **PoC 状态**：Not yet public

## 描述

ELOG中存在拒绝服务漏洞。此漏洞是由于软件在处理HTTP上传请求时存在空指针解引用导致的。若请求中包含drop-count参数，但缺少attachment参数时会触发此漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
