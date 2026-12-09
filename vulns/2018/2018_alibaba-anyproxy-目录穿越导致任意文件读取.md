---
title: Alibaba anyproxy 目录穿越导致任意文件读取
cve: ''
severity: 高危
type: 文件读取
vendor: 阿里云
product: AnyProxy
published: '2018-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TSyos5LU6GFNNDzmCZerE_x9dCQDI78vFfHaah8_sj-NJaGxbTd0GXKXpzgvwQcqECmCpKvh61uTWKNsu3E0komv-FtjdQFIoafECWX0NU4
references:
- https://stack.chaitin.com/vuldb/detail/19ff6bb6-f103-4ab9-8769-ad4a56676ee3
---

# Alibaba anyproxy 目录穿越导致任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TSyos5LU6GFNNDzmCZerE_x9dCQDI78vFfHaah8_sj-NJaGxbTd0GXKXpzgvwQcqECmCpKvh61uTWKNsu3E0komv-FtjdQFIoafECWX0NU4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：AnyProxy
- **收录日期**：2018-06-05
- **PoC 状态**：Not yet public

## 描述

AnyProxy是一个基于NodeJS的，可供插件配置的HTTP/HTTPS代理服务器。AnyProxy存在目录穿越漏洞，攻击者可通过此漏洞读取到敏感文件信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/19ff6bb6-f103-4ab9-8769-ad4a56676ee3
