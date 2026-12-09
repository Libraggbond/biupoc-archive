---
title: 蓝网科技临床浏览系统cloudInterface.php存在sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 蓝网科技临床浏览系统
published: '2024-06-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/APyUTX2DPH89CnkKEAiqXKYyCfzEC94zjk4AVTkRVCbGAqmTetL1og7X9An6gImZmFt8PeTmjILnNZGfW9-QhQtb8VD0fQaZ6pj3JkciShQdg6CddP52nSRFSJD14JG8
references:
- https://www.ddpoc.com/DVB-2024-7289.html
---

# 蓝网科技临床浏览系统cloudInterface.php存在sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/APyUTX2DPH89CnkKEAiqXKYyCfzEC94zjk4AVTkRVCbGAqmTetL1og7X9An6gImZmFt8PeTmjILnNZGfW9-QhQtb8VD0fQaZ6pj3JkciShQdg6CddP52nSRFSJD14JG8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：蓝网科技临床浏览系统
- **收录日期**：2024-06-17
- **PoC 状态**：Not yet public

## 描述

蓝网科技临床浏览系统 存在SQL注入漏洞，未经身份验证的恶意攻击者利用 SQL注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7289.html
