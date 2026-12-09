---
title: rlogin 弱口令漏洞
cve: ''
severity: 严重
type: 弱口令
vendor: ''
product: Gin
published: '2024-04-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6U4JqRuNOxEFrWbw659aDNsHZ_wPbUoguav9wtu_AvbeLPSgS9S0wVcm5AzUwh8
references:
- https://stack.chaitin.com/vuldb/detail/f7880406-f258-444a-b12a-114ab2b386e4
---

# rlogin 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6U4JqRuNOxEFrWbw659aDNsHZ_wPbUoguav9wtu_AvbeLPSgS9S0wVcm5AzUwh8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：弱口令
- **影响产品**：Gin
- **收录日期**：2024-04-25
- **PoC 状态**：Not yet public

## 描述

Rlogin用于因特网主机的远程登录。 它可以使用户坐在联网的主机键盘前，登录进入远距离的另一联网主机，成为那台主机的终端。 这使用户可以方便地操纵世界另一端的主机，就像它就在身边一样。 通过远程登录，本地计算机便能与网络上另一远程计算机取得“联系”，并进行程序交互。当攻击者爆破成功该服务的密码后，相当于获取主机权限，进行任意危险操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/f7880406-f258-444a-b12a-114ab2b386e4
