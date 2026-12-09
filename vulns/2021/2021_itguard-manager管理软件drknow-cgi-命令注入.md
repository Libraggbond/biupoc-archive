---
title: ITGuard-Manager管理软件drknow.cgi-命令注入
cve: ''
severity: 严重
type: 命令注入
vendor: ''
product: ITGuardManager
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UZ8x9_3s8kojdy8PeVqg4nE4_sj9RTXVb-5EbsQ1KfanEpUQfanpFlIAews1CpAG4TXRFySLuWQjlKOdIfK4BYdLKKcuINS8F4IDM-E
references:
- https://www.ddpoc.com/DVB-2021-303.html
---

# ITGuard-Manager管理软件drknow.cgi-命令注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UZ8x9_3s8kojdy8PeVqg4nE4_sj9RTXVb-5EbsQ1KfanEpUQfanpFlIAews1CpAG4TXRFySLuWQjlKOdIfK4BYdLKKcuINS8F4IDM-E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令注入
- **影响产品**：ITGuardManager
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】ITGuard-Manager 【涉及版本】ITGuard-Manager 【漏洞描述】ITGuard-Manager是韩国开发的大型网络设备管理软件。其登入验证页面的username参数由于没有做好敏感字符过滤，所以导致攻击者可以输入‘|’字符进行命令隔离以及执行，最终导致root权限下的任意命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-303.html
