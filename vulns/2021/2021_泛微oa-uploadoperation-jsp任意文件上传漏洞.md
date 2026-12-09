---
title: 泛微OA uploadOperation.jsp任意文件上传漏洞
cve: ''
severity: 高危
type: 任意文件上传
vendor: 泛微
product: 泛微OA
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/itLLZzmrCD84gIEKLaWqSbmGC3b7PgKN05YcJXBqa7Od9C2tuEA9npPC1IltxN1tw0yHMloUNMNF2JSNQJXETeIv8qbQUp-nS7iDVOWYkQ
references:
- https://www.ddpoc.com/DVB-2021-2160.html
---

# 泛微OA uploadOperation.jsp任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/itLLZzmrCD84gIEKLaWqSbmGC3b7PgKN05YcJXBqa7Od9C2tuEA9npPC1IltxN1tw0yHMloUNMNF2JSNQJXETeIv8qbQUp-nS7iDVOWYkQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：泛微OA
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

泛微OA/page/exportImport/uploadOperation.jsp文件存在任意文件上传漏洞，攻击者可以直接上传任意后缀的文件，上传之后的目录在/page/exportImport/fileTransfer/，并且系统没有对上传文件进行重命名。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2160.html
