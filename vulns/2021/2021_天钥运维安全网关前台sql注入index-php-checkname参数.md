---
title: 天钥运维安全网关前台sql注入index.php checkname参数
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 天钥运维安全网关
published: '2021-09-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ui7D6n69HhSDA0snGYHpH6xEJpJXTHTDRGVMZl4GsQF0UPgsZBbigOQl88NhQsOTZQ-j7qMc9ElieJTDCD_AjoVadKbM1UsVvxOOdQlsfPuJ1fYw17wl7TldOw
references:
- https://www.ddpoc.com/DVB-2021-2890.html
---

# 天钥运维安全网关前台sql注入index.php checkname参数

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ui7D6n69HhSDA0snGYHpH6xEJpJXTHTDRGVMZl4GsQF0UPgsZBbigOQl88NhQsOTZQ-j7qMc9ElieJTDCD_AjoVadKbM1UsVvxOOdQlsfPuJ1fYw17wl7TldOw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：天钥运维安全网关
- **收录日期**：2021-09-30
- **PoC 状态**：Not yet public

## 描述

漏洞url在 /ops/index.php?c=Reportguide&a=checkrn 导致的问题checkname参数，可以注出管理员密码

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2890.html
