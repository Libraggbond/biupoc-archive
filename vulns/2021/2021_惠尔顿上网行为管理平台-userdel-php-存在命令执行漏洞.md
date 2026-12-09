---
title: 惠尔顿上网行为管理平台 userdel.php 存在命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: 惠尔顿上网行为管理平台
published: '2021-11-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/owJl88dUpbWrKM92FTe2yQYeJOpUYS6ykdIYJq7PpnO0RD4xIaC4VaA6oMePQ1_mCdRZsCOggZLgf3Hb-dqqdBhO4V2cbWZnY7q8SB6DfjmPIQmqMLNYBZujXBFEg4qdqg
references:
- https://www.ddpoc.com/DVB-2021-3052.html
---

# 惠尔顿上网行为管理平台 userdel.php 存在命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/owJl88dUpbWrKM92FTe2yQYeJOpUYS6ykdIYJq7PpnO0RD4xIaC4VaA6oMePQ1_mCdRZsCOggZLgf3Hb-dqqdBhO4V2cbWZnY7q8SB6DfjmPIQmqMLNYBZujXBFEg4qdqg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：惠尔顿上网行为管理平台
- **收录日期**：2021-11-23
- **PoC 状态**：Not yet public

## 描述

惠尔顿 上网行为管理平台 v10 userdel.php 页面，appName 参数过滤不严格，导致攻击者可执行任意命令

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3052.html
