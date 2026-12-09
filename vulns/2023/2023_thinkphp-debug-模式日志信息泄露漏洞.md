---
title: ThinkPHP Debug 模式日志信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: php
product: PHP
published: '2023-03-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qI1ho8uC9a-BTvt4V-h_RamspcvTHw2Aw5gOEA7rZ5HVo3BVQEcr2i3w9XmtmGYvL1r9hD1l1YZ_QiVMGU3eCVu4M6OqwkSM
references:
- https://stack.chaitin.com/vuldb/detail/b50e6392-1b01-4e90-92fe-1fa0d1860e56
---

# ThinkPHP Debug 模式日志信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qI1ho8uC9a-BTvt4V-h_RamspcvTHw2Aw5gOEA7rZ5HVo3BVQEcr2i3w9XmtmGYvL1r9hD1l1YZ_QiVMGU3eCVu4M6OqwkSM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：PHP
- **收录日期**：2023-03-22
- **PoC 状态**：Not yet public

## 描述

ThinkPHP 是一个免费开源的，快速、简单的面向对象的轻量级PHP开发框架。 ThinkPHP Debug 模式存在日志信息泄露漏洞，在开启Debug的情况下会在Runtime目录下生成日志，攻击者通过构造特殊URL地址，读取日志敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/b50e6392-1b01-4e90-92fe-1fa0d1860e56
