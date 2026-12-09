---
title: Apache CloudStack 代码注入漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: apache
product: Apache CloudStack
published: '2024-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ju4L4dm5IFFmUn-QNDsXkvSSrQML87yxYbr89fZv0gmjZRNHtEkxhPdDPkM-v1I2FVruHHc69AyIF6mZbzac
references: []
---

# Apache CloudStack 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ju4L4dm5IFFmUn-QNDsXkvSSrQML87yxYbr89fZv0gmjZRNHtEkxhPdDPkM-v1I2FVruHHc69AyIF6mZbzac) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Apache CloudStack
- **收录日期**：2024-07-07
- **PoC 状态**：Not yet public

## 描述

Apache CloudStack是美国阿帕奇（Apache）基金会的一套基础架构即服务（IaaS）云计算平台。该平台主要用于部署和管理大型虚拟机网络。 Apache CloudStack 4.18.2.1和4.19.0.2之前版本存在代码注入漏洞，该漏洞源于在未经身份验证的端口上运行时，该端口可能被滥用来在目标虚拟机管理程序和管理服务器主机上运行任意命令。其中一些命令具有命令注入漏洞，可能导致通过可能以特权用户身份运行的主机上的代理执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
