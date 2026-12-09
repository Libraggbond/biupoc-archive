---
title: 致远OA Log4j 组件存在远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: apache
product: 致远OA
published: '2023-11-13 19:02:42'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GMBoShOaG2AU50veHhG5_4cYXz2p12Lax64Ha9YHf3M4DCRPhCaOmXvK0IXkv5xA5LqYJWUVP1PJ56bO7N5QUj1Pl3TEO_2_RHb_tkcz
references:
- https://stack.chaitin.com/vuldb/detail/a0ee8b27-6b74-4e16-bff8-c7f7d577c854
---

# 致远OA Log4j 组件存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GMBoShOaG2AU50veHhG5_4cYXz2p12Lax64Ha9YHf3M4DCRPhCaOmXvK0IXkv5xA5LqYJWUVP1PJ56bO7N5QUj1Pl3TEO_2_RHb_tkcz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：致远OA
- **收录日期**：2023-11-13 19:02:42
- **PoC 状态**：Not yet public

## 描述

在致远OA中使用存在安全问题的Log4j 组件，导致攻击者可以执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a0ee8b27-6b74-4e16-bff8-c7f7d577c854
