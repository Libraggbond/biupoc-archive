---
title: 用友GRP-U8 /servlet/PayReturnForWcp XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入,两高一弱2025
vendor: 用友
product: 用友GRP U8
published: '2025-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/T3LMnp5C1wdn9C14tOIkebc67GB_MW1D70xSs2R4LGRb3mwIYm9oiElhjKLIAZTjvYWHQk7q4Jp4GthzQtp0qQk3g0kegDGZoyBsamj8DEn0zbm19UpQ8nx9KgEl
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BGRP-U8-PayReturnForWcp%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://gitee.com/hxyue/POC1/blob/main/%E7%94%A8%E5%8F%8BGRP-U8-PayReturnForWcp%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135462664
- https://www.cnblogs.com/yuzly/p/13675224.html
- https://zhuanlan.zhihu.com/p/379317139
- https://stack.chaitin.com/vuldb/detail/a46530aa-9215-4734-862c-9782e26357ae
- https://github.com/AboSteam/POPC/blob/main/%E7%94%A8%E5%8F%8BGRP-U8%E5%AD%98%E5%9C%A8XML%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-4962.html
- https://developer.aliyun.com/article/1338240
- https://s4e.io/tools/yonyou-ufida-grp-u8-xxe
---

# 用友GRP-U8 /servlet/PayReturnForWcp XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/T3LMnp5C1wdn9C14tOIkebc67GB_MW1D70xSs2R4LGRb3mwIYm9oiElhjKLIAZTjvYWHQk7q4Jp4GthzQtp0qQk3g0kegDGZoyBsamj8DEn0zbm19UpQ8nx9KgEl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入,两高一弱2025
- **影响产品**：用友GRP U8
- **收录日期**：2025-08-08
- **PoC 状态**：Not yet public

## 描述

用友GRP-U8是一款广泛应用于企业管理的ERP系统，提供财务、供应链、人力资源等模块的综合管理功能。其 /servlet/PayReturnForWcp 接口存在XML外部实体（XXE）注入漏洞，攻击者可以通过构造恶意的XML数据包，利用该漏洞读取服务器上的敏感文件或执行其他恶意操作，从而对系统的安全性造成威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BGRP-U8-PayReturnForWcp%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://gitee.com/hxyue/POC1/blob/main/%E7%94%A8%E5%8F%8BGRP-U8-PayReturnForWcp%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135462664
- https://www.cnblogs.com/yuzly/p/13675224.html
- https://zhuanlan.zhihu.com/p/379317139
- https://stack.chaitin.com/vuldb/detail/a46530aa-9215-4734-862c-9782e26357ae
- https://github.com/AboSteam/POPC/blob/main/%E7%94%A8%E5%8F%8BGRP-U8%E5%AD%98%E5%9C%A8XML%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-4962.html
- https://developer.aliyun.com/article/1338240
- https://s4e.io/tools/yonyou-ufida-grp-u8-xxe
