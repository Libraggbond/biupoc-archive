---
title: Charray's CMS 多个远程文件包含漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Charray's CMS
published: '2007-11-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/toPeymDmr--DID18bF6BHi1MqZYTG3fcof41TGwz1qjs0OXe0X3IDVIiXSUx1tMIAFuEVRruXTLj9GN3e9Z-2U9JKVAZmcU
references:
- https://stack.chaitin.com/vuldb/detail/53c80061-8f95-40a8-9f11-4e89947d6540
---

# Charray's CMS 多个远程文件包含漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/toPeymDmr--DID18bF6BHi1MqZYTG3fcof41TGwz1qjs0OXe0X3IDVIiXSUx1tMIAFuEVRruXTLj9GN3e9Z-2U9JKVAZmcU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Charray's CMS
- **收录日期**：2007-11-30
- **PoC 状态**：Not yet public

## 描述

Charray's CMS中的多个PHP远程文件包含漏洞，远程攻击者借助decoder/中的(1) markdown.php和(2) gallery.php中的ccms_library_path参数的一个URL执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/53c80061-8f95-40a8-9f11-4e89947d6540
