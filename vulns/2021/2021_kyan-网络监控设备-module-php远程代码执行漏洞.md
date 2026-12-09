---
title: Kyan 网络监控设备 module.php远程代码执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: Kyan
published: '2021-09-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gitbJdsYpGNXZM3Y4CjCwLPUGKwkiBHaj_0H3ZBO6LZwJs5Z9CDkBTraEa9BtUw6oGWJ_BhcAGywelvT9F_sXkVv0mqEeYUxfSvSZVfOx7Tk1zx-vA
references:
- https://www.ddpoc.com/DVB-2021-2802.html
---

# Kyan 网络监控设备 module.php远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gitbJdsYpGNXZM3Y4CjCwLPUGKwkiBHaj_0H3ZBO6LZwJs5Z9CDkBTraEa9BtUw6oGWJ_BhcAGywelvT9F_sXkVv0mqEeYUxfSvSZVfOx7Tk1zx-vA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Kyan
- **收录日期**：2021-09-16
- **PoC 状态**：Not yet public

## 描述

Kyan 网络监控设备 module.php可在身份验证的情况下执行任意命令, 配合账号密码泄露漏洞，可以获取服务器权限，存在远程命令执行漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2802.html
