---
title: Apache mod_proxy_ajp模块入站请求体远程拒绝服务漏洞
cve: ''
severity: 中危
type: 拒绝服务
vendor: apache
product: Apache
published: '2010-03-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3SBxgna2hnyKbYejrrM3lstxnayYezZSDs36aEZOSQ852TjVvarmw3_VHpKTyLkVhBFVdibQMaDLh01Rs99KCXIpSanSkzURpewuNzzSwlZXoh4XBJRp_c-Fals
references: []
---

# Apache mod_proxy_ajp模块入站请求体远程拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3SBxgna2hnyKbYejrrM3lstxnayYezZSDs36aEZOSQ852TjVvarmw3_VHpKTyLkVhBFVdibQMaDLh01Rs99KCXIpSanSkzURpewuNzzSwlZXoh4XBJRp_c-Fals) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：拒绝服务
- **影响产品**：Apache
- **收录日期**：2010-03-06
- **PoC 状态**：Not yet public

## 描述

Apache HTTP Server是一款流行的Web服务器。 Apache HTTP Server在处理某些畸形的入站消息时，Apache服务器mod_proxy_ajp模块的modules/proxy/mod_proxy_ajp.c文件中的ap_proxy_ajp_request()函数可能会返回HTTP_INTERNAL_SERVER_ERROR的出错代码。这可能导致后端服务器一直处于出错状态，直到重试超时过期。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
