---
title: vbulletin template/cacheTemplates 路径存在反序列化
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: vbulletin
product: vBulletin
published: '2023-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XsCgq9LOkwlMyZtqQcqo8UVk-3mz8EzQe5SIpkUNITK4kroRw2i-58KA2aL9htiMcL9pQKGabmn0iueblUcDf2S4GsoSn8dyws1ssoxWwA
references:
- https://stack.chaitin.com/vuldb/detail/29fe5c23-4a8d-4d3b-ac0a-475fe10a4281
---

# vbulletin template/cacheTemplates 路径存在反序列化

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XsCgq9LOkwlMyZtqQcqo8UVk-3mz8EzQe5SIpkUNITK4kroRw2i-58KA2aL9htiMcL9pQKGabmn0iueblUcDf2S4GsoSn8dyws1ssoxWwA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：vBulletin
- **收录日期**：2023-03-27
- **PoC 状态**：Not yet public

## 描述

vbulletin template/cacheTemplates 路径存在反序列化，由于为用户提供的输入上对  PHP 的 unserialize() 的不安全使用，导致未经身份验证的攻击者能够删除任意文件，并且在 vBulletin 安装上执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/29fe5c23-4a8d-4d3b-ac0a-475fe10a4281
