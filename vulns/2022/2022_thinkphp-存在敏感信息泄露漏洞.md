---
title: ThinkPHP 存在敏感信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: php
product: PHP
published: '2022-03-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RV8PdMKo5yTYNAvIjai620ri_6a-F9530njvMRsApSk8nVSdGuCxvu6xYztSZ-fSpej9dX0G46dWu8Y4QumWtdFE
references:
- https://stack.chaitin.com/vuldb/detail/9bd67b6e-13f5-4747-8e71-3f34c208cad2
---

# ThinkPHP 存在敏感信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RV8PdMKo5yTYNAvIjai620ri_6a-F9530njvMRsApSk8nVSdGuCxvu6xYztSZ-fSpej9dX0G46dWu8Y4QumWtdFE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：PHP
- **收录日期**：2022-03-26
- **PoC 状态**：Not yet public

## 描述

顶想信息科技 ThinkPHP是中国顶想信息科技公司的一套基于PHP的、开源的、轻量级Web应用程序开发框架。 ThinkPHP Framework v5.0.24 存在安全漏洞，该漏洞源于没有配置 PATHINFO 参数。攻击者可以从 index.php 访问所有系统环境参数。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/9bd67b6e-13f5-4747-8e71-3f34c208cad2
