---
title: 泛微E-Cology9 ModeDateService 前台SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微E-Cology9
published: '2024-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/L4MyCNlI2cTGVV5PJnkj34oCl5CiGnxdjLCWehFlEmSY9fXxDldHNZSr1DOZtDmAA2SHylKCB7Y3Xfxx4Lv6FYaxdxZWlUzegrKfCOaDLkc
references: []
---

# 泛微E-Cology9 ModeDateService 前台SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/L4MyCNlI2cTGVV5PJnkj34oCl5CiGnxdjLCWehFlEmSY9fXxDldHNZSr1DOZtDmAA2SHylKCB7Y3Xfxx4Lv6FYaxdxZWlUzegrKfCOaDLkc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微E-Cology9
- **收录日期**：2024-08-22
- **PoC 状态**：Not yet public

## 描述

泛微OA存在SQL注入漏洞。该漏洞出现在 /services/ModeDateService 路径中，在成功利用此漏洞后，攻击者不仅可以读取、修改或删除数据库中的敏感数据，还可能进一步获取数据库服务器的系统权限，执行系统命令，从而对整个系统造成更广泛的破坏和控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
