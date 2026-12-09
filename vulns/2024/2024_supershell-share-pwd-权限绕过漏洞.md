---
title: SuperShell share_pwd 权限绕过漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: ''
product: SuperShell
published: '2024-02-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/h05_L34hWBb0KDsnF6odvGBzbr3JCbpf9fLDXjckYGGtG-Ny8oc-0TFAGw7TDySTw_o6CYlCK_wHTSWRf071c-bq
references:
- https://www.ddpoc.com/DVB-2024-6283.html
---

# SuperShell share_pwd 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/h05_L34hWBb0KDsnF6odvGBzbr3JCbpf9fLDXjckYGGtG-Ny8oc-0TFAGw7TDySTw_o6CYlCK_wHTSWRf071c-bq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：SuperShell
- **收录日期**：2024-02-28
- **PoC 状态**：Not yet public

## 描述

Supershell 是一个通过 WEB 服务访问的 C2 远程控制平台。SuperShell 存在默认共享账户，并未检测用户名权限，可登录获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6283.html
