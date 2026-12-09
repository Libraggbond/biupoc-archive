---
title: Geneko Routers-目录遍历
cve: ''
severity: 高危
type: 目录遍历
vendor: ''
product: Neko
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nH0WO48Oi6dQSnIirZOUjq9nmf-BnAK-D3D_DbrvGFR64bAP6JRnz3v8Ua0VmWElf44ftg
references:
- https://www.ddpoc.com/DVB-2021-251.html
---

# Geneko Routers-目录遍历

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nH0WO48Oi6dQSnIirZOUjq9nmf-BnAK-D3D_DbrvGFR64bAP6JRnz3v8Ua0VmWElf44ftg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历
- **影响产品**：Neko
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Geneko路由器 【涉及版本】Geneko路由器 【漏洞描述】 Geneko路由器任意文件读取，可以读取etc/passwd,设备的账户配置文件等：/../../../../../../../../../../../../mnt/flash/params/j_admin_admin.params。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-251.html
