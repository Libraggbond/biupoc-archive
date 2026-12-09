---
title: TotoLink 路由器 setting/getPasswordCfg 信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: totolink
product: TotoLink
published: '2023-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nJ-Yk3jhBmB7Pquj6QTQQXnnJTz6LPXHyJ-kcAmv5zAbKFVnh3khBMy_x_Q5Dnj2SPQbI6b4aFUTHezfi84YQsdKKfIDhH7oQN44gbqRv6rBkl5iGxjz
references:
- https://www.iotsec-zone.com/article/382
- https://blingblingxuanxuan.github.io/2021/09/25/analysis-of-totolink-t10/
---

# TotoLink 路由器 setting/getPasswordCfg 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nJ-Yk3jhBmB7Pquj6QTQQXnnJTz6LPXHyJ-kcAmv5zAbKFVnh3khBMy_x_Q5Dnj2SPQbI6b4aFUTHezfi84YQsdKKfIDhH7oQN44gbqRv6rBkl5iGxjz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：TotoLink
- **收录日期**：2023-08-19
- **PoC 状态**：Not yet public

## 描述

totolink 路由器通过 setting/getPasswordCfg接口可以直接获取密码,而且未做鉴权。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.iotsec-zone.com/article/382
- https://blingblingxuanxuan.github.io/2021/09/25/analysis-of-totolink-t10/
