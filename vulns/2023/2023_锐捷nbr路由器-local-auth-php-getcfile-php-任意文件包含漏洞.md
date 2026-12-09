---
title: 锐捷NBR路由器 /local/auth/php/getCfile.php 任意文件包含漏洞
cve: ''
severity: 高危
type: 文件包含
vendor: 锐捷
product: 锐捷NBR路由器
published: '2023-10-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/g9DzFni-pOgZgfzVEzTWDHD4FesA3lMhmS47-mCdbITyH65e6Xmd8XkiPRfO1Sz2mqNpMbPUGbQKuQddWLj9wR3Y_8EPkmtSW8e74oRPS2F4LejwbRU76k_2IE2Xw7oe7NuC
references:
- https://stack.chaitin.com/vuldb/detail/752a46fe-f2eb-45d3-aa20-5e0a05ee15d1
---

# 锐捷NBR路由器 /local/auth/php/getCfile.php 任意文件包含漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g9DzFni-pOgZgfzVEzTWDHD4FesA3lMhmS47-mCdbITyH65e6Xmd8XkiPRfO1Sz2mqNpMbPUGbQKuQddWLj9wR3Y_8EPkmtSW8e74oRPS2F4LejwbRU76k_2IE2Xw7oe7NuC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件包含
- **影响产品**：锐捷NBR路由器
- **收录日期**：2023-10-19
- **PoC 状态**：Not yet public

## 描述

锐捷NBR路由器（版本：2023.08.17.23.08.17(V2.0) ）接口：/local/auth/php/getCfile.php 存在任意文件包含，可导致系统敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/752a46fe-f2eb-45d3-aa20-5e0a05ee15d1
