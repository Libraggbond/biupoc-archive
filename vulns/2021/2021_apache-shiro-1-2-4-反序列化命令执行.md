---
title: Apache Shiro 1.2.4-反序列化命令执行
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: apache
product: Apache Shiro
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sPYln0gpGMMan7sQq1LJMBZziGheYNrQSkAOIvGmFchSzxFYfyOtr4R6_fk_tm9-VFxbtLB88ohaLfDx9f7F4L2FAwVIlA
references:
- https://www.ddpoc.com/DVB-2021-66.html
---

# Apache Shiro 1.2.4-反序列化命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sPYln0gpGMMan7sQq1LJMBZziGheYNrQSkAOIvGmFchSzxFYfyOtr4R6_fk_tm9-VFxbtLB88ohaLfDx9f7F4L2FAwVIlA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：Apache Shiro
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Apache Shiro 【涉及版本】 1.2.4 【漏洞描述】 Apache Shiro1.2.4反序列化导致的命令执行漏洞，在cookie中的rememberMe参数添加恶意代码，可导致反序列化命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-66.html
