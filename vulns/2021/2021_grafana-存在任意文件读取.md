---
title: Grafana 存在任意文件读取
cve: ''
severity: 中危
type: 文件读取
vendor: grafana
product: Grafana
published: '2021-12-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jxgzzveXqDEodF5UkeCIsQCdrlF82Zyy2uZf2Z6VjBc1UY9N2UlMEz-Nn_geneP5O8UqDvQvdUncx7k
references:
- https://stack.chaitin.com/vuldb/detail/070e8517-a11d-44ef-bd04-52f7de65b605
---

# Grafana 存在任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jxgzzveXqDEodF5UkeCIsQCdrlF82Zyy2uZf2Z6VjBc1UY9N2UlMEz-Nn_geneP5O8UqDvQvdUncx7k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：Grafana
- **收录日期**：2021-12-08
- **PoC 状态**：Not yet public

## 描述

Grafana 8.0.0-beta1至8.3.0存在路径遍历漏洞，攻击者可利用该漏洞执行目录遍历攻击，访问本地文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/070e8517-a11d-44ef-bd04-52f7de65b605
