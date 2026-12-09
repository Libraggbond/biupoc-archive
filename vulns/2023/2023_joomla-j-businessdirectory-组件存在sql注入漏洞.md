---
title: Joomla J-BusinessDirectory 组件存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: joomla
product: Joomla
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/k_RhiLaPbkEqw06XlJrt3GCBdg0UwbQP2nSC-F4KPT5zjNqxdHQK4dsssopXFd5ziUIusIErC_usq_lU1O_hCt36PByIOEDMVEKz8oyMJbNC
references:
- https://www.exploit-db.com/exploits/46230
- https://www.exploit-db.com/exploits/41411
---

# Joomla J-BusinessDirectory 组件存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k_RhiLaPbkEqw06XlJrt3GCBdg0UwbQP2nSC-F4KPT5zjNqxdHQK4dsssopXFd5ziUIusIErC_usq_lU1O_hCt36PByIOEDMVEKz8oyMJbNC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Joomla
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

Joomla插件J-BusinessDirectory 4.9.7版本type参数SQL注入，可能造成数据泄露，甚至服务器被入侵。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/46230
- https://www.exploit-db.com/exploits/41411
