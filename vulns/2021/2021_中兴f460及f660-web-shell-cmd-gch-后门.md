---
title: 中兴F460及F660 web_shell_cmd.gch-后门
cve: ''
severity: 高危
type: 后门
vendor: 中兴
product: 中兴F460及F660
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aB6dO0bspf2daCkmQvG4sfaLpBH_f8ZlCnQBiPDNfv03FdnudB19YERWban7A6V3azn6xqE1ME_vLMyQfe71zwlIAQ
references:
- https://www.ddpoc.com/DVB-2021-1826.html
---

# 中兴F460及F660 web_shell_cmd.gch-后门

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aB6dO0bspf2daCkmQvG4sfaLpBH_f8ZlCnQBiPDNfv03FdnudB19YERWban7A6V3azn6xqE1ME_vLMyQfe71zwlIAQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：后门
- **影响产品**：中兴F460及F660
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】中兴路由器 【涉及版本】中兴F460及F660 【漏洞描述】 ZTEF460/F660存在未经身份验证的后门。web_shell_cmd.gch脚本接受未经身份验证的命令。该脚本有时可以从WAN接口访问，攻击者在某些情况下可利用该后门执行任意管理员命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1826.html
