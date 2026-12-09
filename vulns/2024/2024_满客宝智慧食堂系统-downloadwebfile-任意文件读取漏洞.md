---
title: 满客宝智慧食堂系统 downloadWebFile 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 满客宝智慧食堂系统
published: '2024-08-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2nGFN8SLg5qsH66qUMoJJaKzcxNqHQKd9ugE0ddbu64Ly6XNT-H7Q1SNogVMy03dKQ1Fn3nBUzvErvb9YqdVDxYfZ06OWShFs2CHjbbeWavJw3KSR1fbuFAU82-vyZ8
references: []
---

# 满客宝智慧食堂系统 downloadWebFile 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2nGFN8SLg5qsH66qUMoJJaKzcxNqHQKd9ugE0ddbu64Ly6XNT-H7Q1SNogVMy03dKQ1Fn3nBUzvErvb9YqdVDxYfZ06OWShFs2CHjbbeWavJw3KSR1fbuFAU82-vyZ8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：满客宝智慧食堂系统
- **收录日期**：2024-08-01
- **PoC 状态**：Not yet public

## 描述

满客宝智慧食堂系统的/base/api/v1/kitchenVideo/downloadWebFile.swagger接口存在任意文件读取漏洞。攻击者可以通过构造特定的请求，利用该漏洞读取服务器上的任意文件。漏洞出现在对ossKey参数的处理上，由于未对输入路径进行严格的验证和限制，攻击者可以通过目录遍历（例如使用../）读取服务器上的敏感文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
