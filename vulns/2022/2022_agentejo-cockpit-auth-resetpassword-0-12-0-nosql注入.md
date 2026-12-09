---
title: Agentejo Cockpit /auth/resetpassword < 0.12.0 NoSQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Cockpit
published: '2022-10-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uFIokuV5KpkbtQ-1yK2TSPVEs4gHEyJffsuGXRJ_Zxs0feSlmkrZaUc2XK35aNZ1FXcDRWzmYgN7CFGVcJpXS7uMgKW-HhP2C5j2VqgN0ylm
references:
- https://www.ddpoc.com/DVB-2022-3973.html
---

# Agentejo Cockpit /auth/resetpassword < 0.12.0 NoSQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uFIokuV5KpkbtQ-1yK2TSPVEs4gHEyJffsuGXRJ_Zxs0feSlmkrZaUc2XK35aNZ1FXcDRWzmYgN7CFGVcJpXS7uMgKW-HhP2C5j2VqgN0ylm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Cockpit
- **收录日期**：2022-10-20
- **PoC 状态**：Not yet public

## 描述

0.12.0之前的Agentejo Cockpit允许通过Auth控制器的Controller/Auth.phpresetpassword函数进行NoSQL注入

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3973.html
