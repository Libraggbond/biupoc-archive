---
title: 用友NC IServiceEntry 接口存在XML实体注入
cve: ''
severity: 高危
type: XXE
vendor: 用友
product: 用友NC
published: '2024-03-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VtWRGPkG2UIdf0UFGVBUQRhqkkC9HSUQlaCdLS6RmhXFIJA2Ex58A0RDyQKO-kDjUpNRalvDHqYHhOpP6e-IPgYalhfX0s0MerdSEbk
references:
- https://mrxn.net/jswz/yonyou-nc-IServiceEntryPoint-getResult-xxe.html
- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://deded.de/archives/0b515c16-5153-43ff-9369-a113aa8349aa
- https://www.cnblogs.com/pursue-security/p/17775864.html
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC_CLOUD_smartweb2.RPC.d_XML%E5%A4%96%E9%83%A8%E5%AE%9E%E4%BD%93%E6%B3%A8%E5%85%A5.md
---

# 用友NC IServiceEntry 接口存在XML实体注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VtWRGPkG2UIdf0UFGVBUQRhqkkC9HSUQlaCdLS6RmhXFIJA2Ex58A0RDyQKO-kDjUpNRalvDHqYHhOpP6e-IPgYalhfX0s0MerdSEbk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XXE
- **影响产品**：用友NC
- **收录日期**：2024-03-05
- **PoC 状态**：Not yet public

## 描述

用友NC nc.uap.oba.wordWebservice.IServiceEntry XXE漏洞，攻击者可构造恶意请求使YonYou NC 请求恶意的XML文档，从而触发XXE，从而可造成敏感信息泄漏等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-IServiceEntryPoint-getResult-xxe.html
- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://deded.de/archives/0b515c16-5153-43ff-9369-a113aa8349aa
- https://www.cnblogs.com/pursue-security/p/17775864.html
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC_CLOUD_smartweb2.RPC.d_XML%E5%A4%96%E9%83%A8%E5%AE%9E%E4%BD%93%E6%B3%A8%E5%85%A5.md
