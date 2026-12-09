---
title: 黄药师药业管理软件 /XSDService.asmx GetPdaTable SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI
vendor: ''
product: 黄药师药业管理软件
published: '2025-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LNjr3FdwqZt5EcxXwqTcTANdgFqpBH-ZIU1o4xADLLqb5bYZg-rO-XG18qbbX2DpjxRSUPUol78jLSEWG7Im6YJnD8FzbOXo8LKLIRoMRxc4wzhSfMz8WiPEacEmuFKvk6XUyg
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E9%BB%84%E8%8D%AF%E5%B8%88/%E8%8D%AF%E4%B8%9A%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6XSDService.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3449196.html
- https://www.gm7.org/archives/22396
- https://cn-sec.com/archives/4835772.html
- https://github.com/oLy0/Vulnerability/blob/main/wpoc/%E9%BB%84%E8%8D%AF%E5%B8%88/%E8%8D%AF%E4%B8%9A%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6XSDService.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/miaoshouhuangyaoshi/article/details/87916625
- https://www.ddpoc.com/DVB-2024-8507.html
---

# 黄药师药业管理软件 /XSDService.asmx GetPdaTable SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LNjr3FdwqZt5EcxXwqTcTANdgFqpBH-ZIU1o4xADLLqb5bYZg-rO-XG18qbbX2DpjxRSUPUol78jLSEWG7Im6YJnD8FzbOXo8LKLIRoMRxc4wzhSfMz8WiPEacEmuFKvk6XUyg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI
- **影响产品**：黄药师药业管理软件
- **收录日期**：2025-03-14
- **PoC 状态**：Not yet public

## 描述

黄药师药业管理软件是一款专为药业管理设计的软件，提供全面的药品管理功能。该漏洞存在于/XSDService.asmx接口中的GetPdaTable实例，攻击者可以通过构造恶意的SQL语句，利用SQL注入漏洞获取数据库中的敏感信息，可能导致数据泄露、篡改等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E9%BB%84%E8%8D%AF%E5%B8%88/%E8%8D%AF%E4%B8%9A%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6XSDService.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3449196.html
- https://www.gm7.org/archives/22396
- https://cn-sec.com/archives/4835772.html
- https://github.com/oLy0/Vulnerability/blob/main/wpoc/%E9%BB%84%E8%8D%AF%E5%B8%88/%E8%8D%AF%E4%B8%9A%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6XSDService.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/miaoshouhuangyaoshi/article/details/87916625
- https://www.ddpoc.com/DVB-2024-8507.html
