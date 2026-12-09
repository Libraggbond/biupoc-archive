---
title: JeecgBoot 积木报表 jmLink 权限绕过漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: jeecg
product: Jeecg
published: '2024-08-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0V36N9eE0AH5UHvHgV0DqVZpgxk9uTh1iKZM-_-t9DxhHxrRYQueda57QxUVFRUJaELVX-SdRhdqLsCM1EZKJO7r-j-6A_eA6C4J
references: []
---

# JeecgBoot 积木报表 jmLink 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0V36N9eE0AH5UHvHgV0DqVZpgxk9uTh1iKZM-_-t9DxhHxrRYQueda57QxUVFRUJaELVX-SdRhdqLsCM1EZKJO7r-j-6A_eA6C4J) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：Jeecg
- **收录日期**：2024-08-29
- **PoC 状态**：Not yet public

## 描述

该漏洞源于权限设置不安全，攻击者在请求中添加特定参数，即可绕过授权机制，从而查看敏感信息并通过 表达式注入实现远程代码执行

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
