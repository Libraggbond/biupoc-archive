---
title: Phpok 目录遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: php
product: PHP
published: '2024-12-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/29kFz2FJEFGzJr7NUTlqn7Cpln_GuXjhxr33sU-UDHToJnuOKRbHX6BxwsWWuXiX1w
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-84226
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-47536
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-84227
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/PHPOK/PHPOK%205.5%20csrf%2B%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9Egetshell/
- https://zone.huoxian.cn/d/866-phpokcms
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# Phpok 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/29kFz2FJEFGzJr7NUTlqn7Cpln_GuXjhxr33sU-UDHToJnuOKRbHX6BxwsWWuXiX1w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：PHP
- **收录日期**：2024-12-24
- **PoC 状态**：Not yet public

## 描述

目录遍历漏洞，也称为路径遍历，是一种安全漏洞，攻击者通过修改文件路径参数来访问系统上不允许的文件和目录。这种漏洞通常发生在应用程序没有正确验证文件路径或用户输入的情况下，攻击者可以利用特定的路径遍历字符（如'..'或'/'）来绕过正常的访问控制，读取、修改或删除敏感文件，甚至可能获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2021-84226
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-47536
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-84227
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/PHPOK/PHPOK%205.5%20csrf%2B%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9Egetshell/
- https://zone.huoxian.cn/d/866-phpokcms
- https://github.com/Mr-xn/Penetration_Testing_POC
