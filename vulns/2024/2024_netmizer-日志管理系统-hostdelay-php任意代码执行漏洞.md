---
title: NetMizer 日志管理系统 hostdelay.php任意代码执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: NetMizer
published: '2024-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bnZd_CLaOGTNJGBpSBu-oeu2yTr0VSPos0EPCtSYA6Utb7Au_j3QDELbWNLwNEed1I29TTOpIEKtvYvVmDOZA_fnPwEYcB_WULgmYpkeN_jZYWL6wom7qvwqsQI
references:
- https://www.ddpoc.com/DVB-2024-6153.html
---

# NetMizer 日志管理系统 hostdelay.php任意代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bnZd_CLaOGTNJGBpSBu-oeu2yTr0VSPos0EPCtSYA6Utb7Au_j3QDELbWNLwNEed1I29TTOpIEKtvYvVmDOZA_fnPwEYcB_WULgmYpkeN_jZYWL6wom7qvwqsQI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：NetMizer
- **收录日期**：2024-02-19
- **PoC 状态**：Not yet public

## 描述

NetMizer是提供集成应用交付和应用安全解决方案以实现业务智能网络的优秀全球供应商,为全球企业和运营商提供确保关键业务应用的全面可用性、高性能和完善的安全性的解决方案。NetMizer日志管理系统hostdelay.php存在命令执行漏洞，未经身份验证的攻击者可通过该漏洞在服务器端任意执行命令，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6153.html
