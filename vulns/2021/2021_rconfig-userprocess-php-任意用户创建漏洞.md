---
title: rConfig userprocess.php 任意用户创建漏洞
cve: ''
severity: 高危
type: 任意用户注册
vendor: rconfig
product: rConfig
published: '2021-05-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/R_FrC9970Cx7487xOzHWic2EIPbyCQxE0DYVOea-KHMh0k8F_-Uu-MtkIk3C95Hqqqx2cDMczKXl-79dUM75eeFUr7qT42EmHXKe
references:
- https://www.ddpoc.com/DVB-2021-2462.html
---

# rConfig userprocess.php 任意用户创建漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/R_FrC9970Cx7487xOzHWic2EIPbyCQxE0DYVOea-KHMh0k8F_-Uu-MtkIk3C95Hqqqx2cDMczKXl-79dUM75eeFUr7qT42EmHXKe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意用户注册
- **影响产品**：rConfig
- **收录日期**：2021-05-10
- **PoC 状态**：Not yet public

## 描述

rConfig userprocess.php存在任意用户创建漏洞，发送特定的请求包攻击者可以创建管理员账户登录后台,出现漏洞的原因是对权限设定错误，任何人都可以通过访问这个文件创建管理员用户。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2462.html
