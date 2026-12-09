---
title: Alibaba AnyProxy fetchBody 任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: 阿里云
product: AnyProxy
published: '2021-11-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SHU62hK3NNf4FAdGj9FqPHY71lGP081gxSs-f36InphzTI0mAXpkjsQCsCFVQgQ5Lp3hXBwXewZaHfMZWX3VdG4PBWETp86jiEGLQ3p_
references:
- https://www.ddpoc.com/DVB-2021-2975.html
---

# Alibaba AnyProxy fetchBody 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SHU62hK3NNf4FAdGj9FqPHY71lGP081gxSs-f36InphzTI0mAXpkjsQCsCFVQgQ5Lp3hXBwXewZaHfMZWX3VdG4PBWETp86jiEGLQ3p_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：AnyProxy
- **收录日期**：2021-11-03
- **PoC 状态**：Not yet public

## 描述

AnyProxy是阿里巴巴基于 Node.js 开发的一款开源代理服务器。AnyProxyfetchBody存在任意文件读取漏洞，攻击者可通过该漏洞读取敏感文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2975.html
