---
title: 金蝶协作办公系统get_selected.jsp-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: 金蝶
product: 金蝶协作办公系统
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_4c6Eo0tbj9EI4BeWqcOfTCYIercGAHlYfSZ1I99rxWPZgiNw2yXZyqE6KWBEa8IxCqgknPFGOqdVPHq6xW6DNBMlaY8XXfoIvX6Abg
references:
- https://www.ddpoc.com/DVB-2021-1156.html
---

# 金蝶协作办公系统get_selected.jsp-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_4c6Eo0tbj9EI4BeWqcOfTCYIercGAHlYfSZ1I99rxWPZgiNw2yXZyqE6KWBEa8IxCqgknPFGOqdVPHq6xW6DNBMlaY8XXfoIvX6Abg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金蝶协作办公系统
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】金蝶协作办公系统 【漏洞描述】该系统get_selected.jsp页面ids参数过滤不严导致SQL注入漏洞，可造成信息数据泄露，攻击者可利用该漏洞执行SQL指令，甚至入侵服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1156.html
