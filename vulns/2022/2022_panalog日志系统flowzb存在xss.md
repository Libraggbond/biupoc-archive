---
title: Panalog日志系统flowzb存在XSS
cve: ''
severity: 低危
type: XSS
vendor: ''
product: Panalog
published: '2022-12-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/icfENoOrm9KeEnRTJKxNbWuIfpaUNq0LJD9gZMACmiWTnROrIB2JijGRSFlWhrFyB-Yv-qsVMdS6ygKTBA
references:
- https://www.ddpoc.com/DVB-2022-4007.html
---

# Panalog日志系统flowzb存在XSS

> 数据来源：[BiuPoC](https://poc.biu.life/ti/icfENoOrm9KeEnRTJKxNbWuIfpaUNq0LJD9gZMACmiWTnROrIB2JijGRSFlWhrFyB-Yv-qsVMdS6ygKTBA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：XSS
- **影响产品**：Panalog
- **收录日期**：2022-12-06
- **PoC 状态**：Not yet public

## 描述

Panabit日志审计系统可以收集来自用户的所有日志数据,包括Session数据、事件数据和身份数据,并对数据进行有效的加工处理,处理方式包括排名、分布、趋势和相似性。该设备存在反射XSS漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-4007.html
