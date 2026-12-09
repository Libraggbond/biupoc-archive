---
title: 用友 NCCloud FS文件管理时间盲注
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2023-01-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6Ayznx2i7N6LI9d3E1TQbhJ72VKxQuLynDb4jpS08CrpTKSH0zH8Mqss1BHTGrGp1nD1CPZMRo3vM_2sCLknw89PEls
references:
- https://www.ddpoc.com/DVB-2023-4020.html
---

# 用友 NCCloud FS文件管理时间盲注

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6Ayznx2i7N6LI9d3E1TQbhJ72VKxQuLynDb4jpS08CrpTKSH0zH8Mqss1BHTGrGp1nD1CPZMRo3vM_2sCLknw89PEls) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2023-01-06
- **PoC 状态**：Not yet public

## 描述

用友 NCCloud FS文件管理登录页面对用户名参数没有过滤，存在SQL注入

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4020.html
