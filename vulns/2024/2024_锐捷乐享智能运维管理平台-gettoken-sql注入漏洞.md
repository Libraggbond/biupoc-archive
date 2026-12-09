---
title: 锐捷乐享智能运维管理平台 getToken SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 锐捷
product: 锐捷乐享智能运维管理平台
published: '2024-08-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eI-ofdPZBKTSNJXGqN7tGwKF6DOPzArZeQmOMYdogIiOPZd3Eak15TXWdx5QaP7WnvHdNzB1PFEn0KoBO23ILgTWwMLNow3kuF9QQu58-fAAU84bWIOxvQ
references: []
---

# 锐捷乐享智能运维管理平台 getToken SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eI-ofdPZBKTSNJXGqN7tGwKF6DOPzArZeQmOMYdogIiOPZd3Eak15TXWdx5QaP7WnvHdNzB1PFEn0KoBO23ILgTWwMLNow3kuF9QQu58-fAAU84bWIOxvQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：锐捷乐享智能运维管理平台
- **收录日期**：2024-08-15
- **PoC 状态**：Not yet public

## 描述

星网锐捷乐享智能运维管理平台存在SQL注入漏洞。该漏洞出现在 /auth-ui/v1/api/user/token/getToken 路径中，攻击者可以通过注入恶意SQL代码来操纵数据库。在成功利用此漏洞后，攻击者不仅可以读取、修改或删除数据库中的敏感数据，还可能进一步获取数据库服务器的系统权限，执行系统命令，从而对整个系统造成更广泛的破坏和控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
