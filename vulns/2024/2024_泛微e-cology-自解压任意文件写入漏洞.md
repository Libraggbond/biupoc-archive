---
title: 泛微e-cology 自解压任意文件写入漏洞
cve: ''
severity: 严重
type: 文件写入
vendor: 泛微
product: 泛微e-cology
published: '2024-09-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QtkKVcza3GHqj2_kbEbUYG2qWiys43gkAehUL_iz7NSAo2eqnyxkoUdcV8WFnigO2NK2h-JH2gVS0tmH6chm7WLMSxIYgJwLEmd7
references:
- https://stack.chaitin.com/vuldb/detail/430ce5c5-93f2-4c35-8bfd-53b93896c28c
- https://www.oschina.net/news/303431
- https://www.secevery.com/toBugInfo?id=1815577040334790657
---

# 泛微e-cology 自解压任意文件写入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QtkKVcza3GHqj2_kbEbUYG2qWiys43gkAehUL_iz7NSAo2eqnyxkoUdcV8WFnigO2NK2h-JH2gVS0tmH6chm7WLMSxIYgJwLEmd7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件写入
- **影响产品**：泛微e-cology
- **收录日期**：2024-09-25
- **PoC 状态**：Not yet public

## 描述

该漏洞是通过/api/doc/upload/uploadFile接口上传压缩文件后利用/api/systemExpAndImp/systemImport/getSystemImportModule触发zip自解压从而实现文件写入。攻击者利用此漏洞可上传webshell获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/430ce5c5-93f2-4c35-8bfd-53b93896c28c
- https://www.oschina.net/news/303431
- https://www.secevery.com/toBugInfo?id=1815577040334790657
