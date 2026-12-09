---
title: 东胜物流软件 YJCX.aspx 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 东胜
product: 东胜物流管理软件
published: '2025-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UBk8597sLWrSDGHDIkGhrhQPwYQKbrYp7WjUA8qnOpAsq-NWDEeYpWf8DmSG_1e1B0OR1R0qnvuc0kqS3uQumJzeYJTC028qjIz2vq0
references:
- https://www.ddpoc.com/DVB-2025-10321.html
- https://www.wlaqsys.com/archives/12182
- https://www.wlaqsys.com/archives/12189
- https://xvi.vulbox.com/detail/1988872008682835968
- https://buaq.net/go-375540.html
- https://mul-e.com/IT-headline-20251124.html
- https://cn-sec.com/archives/4661973.html
---

# 东胜物流软件 YJCX.aspx 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UBk8597sLWrSDGHDIkGhrhQPwYQKbrYp7WjUA8qnOpAsq-NWDEeYpWf8DmSG_1e1B0OR1R0qnvuc0kqS3uQumJzeYJTC028qjIz2vq0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流管理软件
- **收录日期**：2025-11-07
- **PoC 状态**：Not yet public

## 描述

东胜物流软件是青岛东胜伟业软件有限公司一款集订单管理、仓库管理、运输管理等多种功能于一体的物流管理软件。该公司初创于2004年11月（前身为青岛景宏物流信息技术有限公司），专注于航运物流相关环节的产品和服务。东胜物流信息管理系统货代版采用MS-SQLserver大型数据库，结合B/S+C/S的程序架构，流程简捷、严密、灵活，功能强大。具有良好的口碑和广泛的覆盖率。东胜物流软件YJCX.aspx 存在SQL注入漏洞，攻击者可获取数据库敏感数据，造成信息泄露

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-10321.html
- https://www.wlaqsys.com/archives/12182
- https://www.wlaqsys.com/archives/12189
- https://xvi.vulbox.com/detail/1988872008682835968
- https://buaq.net/go-375540.html
- https://mul-e.com/IT-headline-20251124.html
- https://cn-sec.com/archives/4661973.html
