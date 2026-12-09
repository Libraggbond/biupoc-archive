---
title: Keking kkFileview 路径遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: keking
product: kkFileView
published: '2022-02-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gkfV0RCVtuDjDbUP5VTwY6nVqzIx1luZ1j_uKYwveEVm1jt40teNI-NADbmlQw4CMavN-U-AqZUOrK1CEw
references:
- https://stack.chaitin.com/vuldb/detail/bf52006a-21b7-42c5-9c06-61383d66b6f2
---

# Keking kkFileview 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gkfV0RCVtuDjDbUP5VTwY6nVqzIx1luZ1j_uKYwveEVm1jt40teNI-NADbmlQw4CMavN-U-AqZUOrK1CEw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：kkFileView
- **收录日期**：2022-02-15
- **PoC 状态**：Not yet public

## 描述

Keking KkFileview是中国凯京科技（Keking）公司的一个 Spring-Boot 打造文件文档在线预览项目。 Keking kkFileview 存在安全漏洞，该漏洞源于存在通过目录遍历漏洞读取任意文件，可能导致相关主机上的敏感文件泄漏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/bf52006a-21b7-42c5-9c06-61383d66b6f2
