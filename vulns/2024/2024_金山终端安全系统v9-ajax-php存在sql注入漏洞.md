---
title: 金山终端安全系统V9 ajax.php存在sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 金山终端安全系统
published: '2024-07-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iBHlti9fDmw5CBJTZDFhZa0x8LpNOQgZuDKsRnixJ361C1UoaHSa4qhdxCI19M47rh7X78jIG3DlvkqBNW96KXV4aS0LUydo_Qt8tuvHwkG9PAk
references:
- https://www.ddpoc.com/DVB-2024-7593.html
---

# 金山终端安全系统V9 ajax.php存在sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iBHlti9fDmw5CBJTZDFhZa0x8LpNOQgZuDKsRnixJ361C1UoaHSa4qhdxCI19M47rh7X78jIG3DlvkqBNW96KXV4aS0LUydo_Qt8tuvHwkG9PAk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金山终端安全系统
- **收录日期**：2024-07-23
- **PoC 状态**：Not yet public

## 描述

金山终端安全系统V9.0是专门为政府、军工、能源、教育、医疗及集团化企业设计的终端安全管理平台，是根据多年来市场需求及安全威胁的不断快速迭代，在V8.5基础上的全面升级，全面统管终端安全。系统集成了恶意代码快速查杀、安全攻击实时防护、全方位桌面件管理、丰富的运维支撑、灵活的漏洞补丁管理细粒度的外设管控以及多维度的日志审计回溯功能，增强了包括从异常检测、行为安全管控行为加固、安全运维及安全事件回溯等维度时间终端整体安全防护，是一款一战式终端安全管理EDR产品。该系统存在前台sql注入导致命令执行漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7593.html
