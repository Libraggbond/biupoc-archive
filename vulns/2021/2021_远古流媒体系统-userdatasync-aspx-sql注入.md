---
title: 远古流媒体系统 UserDataSync.aspx-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 远古流媒体系统
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/X5tWNYQq2W8jEEbxPnLJ5FL_veqNvr4K1a-1OfrrJAoOVm3bjAOHOWZUDAPs52PCfgguWGTyo5RMWMItcvPkN11WnqJ6N0TtP5dCrA
references:
- https://www.ddpoc.com/DVB-2021-1604.html
---

# 远古流媒体系统 UserDataSync.aspx-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X5tWNYQq2W8jEEbxPnLJ5FL_veqNvr4K1a-1OfrrJAoOVm3bjAOHOWZUDAPs52PCfgguWGTyo5RMWMItcvPkN11WnqJ6N0TtP5dCrA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：远古流媒体系统
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】远古流媒体系统 【漏洞描述】远古流媒体系统的/VIEWGOOD/ADI/portal/UserDataSync.aspx文件UserGUID参数存在POST注入漏洞，可造成信息数据泄露，攻击者可利用该漏洞执行SQL指令，甚至入侵服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1604.html
