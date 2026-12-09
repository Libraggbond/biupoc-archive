---
title: phpMyAdmin 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: php
product: PHP
published: '2019-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fh_61thVMFLlQhAIkxo_9xFtkzB8dchTBBzX-A7jGjyZEC46I2eKB8Pem5iEea8NYIBPIfUJx38
references:
- https://stack.chaitin.com/vuldb/detail/76840728-ee32-4b51-86c7-008280864d30
---

# phpMyAdmin 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fh_61thVMFLlQhAIkxo_9xFtkzB8dchTBBzX-A7jGjyZEC46I2eKB8Pem5iEea8NYIBPIfUJx38) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：PHP
- **收录日期**：2019-01-27
- **PoC 状态**：Not yet public

## 描述

phpMyAdmin是Phpmyadmin团队的一套免费的、基于Web的MySQL数据库管理工具。该工具能够创建和删除数据库，创建、删除、修改数据库表，执行SQL脚本命令等。 phpMyAdmin 4.8.5之前版本中存在安全漏洞。当AllowArbitraryServer配置被设置成为‘true’时，攻击者可利用该漏洞读取服务器上的任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/76840728-ee32-4b51-86c7-008280864d30
