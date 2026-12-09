---
title: PHP zend_hash_destroy未初始化指针代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: php
product: PHP
published: '2024-02-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/D3rac1UW6FMgvtkHGhh8w6j8rez0_xkwS7rlG-vvNTJULx6PivNIIDH81LhIn02qcF7iwdJIKWZSqs1DVz8epQx5X0LK8I41s42fnGXpWqtRmzIY
references: []
---

# PHP zend_hash_destroy未初始化指针代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/D3rac1UW6FMgvtkHGhh8w6j8rez0_xkwS7rlG-vvNTJULx6PivNIIDH81LhIn02qcF7iwdJIKWZSqs1DVz8epQx5X0LK8I41s42fnGXpWqtRmzIY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：PHP
- **收录日期**：2024-02-29
- **PoC 状态**：Not yet public

## 描述

PHP存在未初始化指针访问漏洞，此漏洞是由于调用反序列化PHP函数时使用了未初始化的内存导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
