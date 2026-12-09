---
title: Novell Moonlight Mono RuntimeHelpers.InitializeArray方法权限许可和访问控制漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Novell Moonlight
published: '2011-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ucBH4E1jBrotZPv8u2ezULz1Am-mJ5FfDf4NzTI69MPn3degu5lW0xGxy0QIazhKbEEcuXg_uf-zhBUDGBDzxTU3awN57fqons23zxiw4NzHMAGmuvjXtUs8HBvX1QwSR8JRjvI0h1pk7jtzv2Vj4PPXCGM_6Q
references:
- https://stack.chaitin.com/vuldb/detail/4f64f632-7845-4c96-bf72-e3b9845a39dc
---

# Novell Moonlight Mono RuntimeHelpers.InitializeArray方法权限许可和访问控制漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ucBH4E1jBrotZPv8u2ezULz1Am-mJ5FfDf4NzTI69MPn3degu5lW0xGxy0QIazhKbEEcuXg_uf-zhBUDGBDzxTU3awN57fqons23zxiw4NzHMAGmuvjXtUs8HBvX1QwSR8JRjvI0h1pk7jtzv2Vj4PPXCGM_6Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Novell Moonlight
- **收录日期**：2011-04-14
- **PoC 状态**：Not yet public

## 描述

Mono是一个自由开源的项目。该项目的目标是创建一系列符合ECMA标准（Ecma-334和Ecma-335）的.NET工具，包括C#编译器和通用语言架构。 当使用Moonlight 2.4.1之前的2.x版本或者3.99.3之前的3.x版本时，Mono中的metadata/icall.c的RuntimeHelpers.InitializeArray方法没有正确限制数据类型。远程攻击者可以借助特制媒体文件修改内部只读数据结构，导致拒绝服务（插件崩溃）或破坏安全管理器的内部状态，并绕过Moonlight的沙箱限制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/4f64f632-7845-4c96-bf72-e3b9845a39dc
