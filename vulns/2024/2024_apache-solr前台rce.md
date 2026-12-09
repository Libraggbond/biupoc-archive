---
title: Apache Solr前台RCE
cve: ''
severity: 高危
type: 远程命令执行
vendor: apache
product: Apache Solr
published: '2024-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XLhqQsNk4LjcFjPnB3STAX7DRuHjrnbhcmdDpzdBTS3zOi_9rrgIjRSIJiQ
references: []
---

# Apache Solr前台RCE

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XLhqQsNk4LjcFjPnB3STAX7DRuHjrnbhcmdDpzdBTS3zOi_9rrgIjRSIJiQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Apache Solr
- **收录日期**：2024-08-08
- **PoC 状态**：Not yet public

## 描述

Apachesolr在修改系统配置时，会重新对core进行加载。会远程文件进行拉取并加载到内存中，此时创建恶意同名类，添加恶意代码，在调取相应类时便执行了恶意代码，造成了远程代码执行的危害。此漏洞导致apachesolr服务完全沦陷，攻击者可以通过此系统为跳板进行内部网段攻击。Apache作为全文搜索服务器，存储了大量企业信息，企业使用apachesolr作为全文搜索，攻击者可以精心构造敏感关键词。利用apachesolr对企业数据进行大量的检索,收集敏感信息，如用户名密码、私钥、内部架构、内部通知、论坛消息等等。攻击者可以通过收集的信息进行下一步扩散攻击，此系统的的沦陷使企业数据安全受到严重危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
