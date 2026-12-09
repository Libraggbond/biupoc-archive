---
title: 网御星云SSLVPN /FileManager.jsp 路径存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 网御星云
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_sv1CqAtGkE7ixNUiuSQMe4-Qo6-EWVXo68JHhwlGcFgf4IV8AN9ygu9MniCeM2zJpTMBddwbHvaTiIXXaSacbzdDVaZKlcXrHEsvViPJS_9erSBOdSpqaohZYzRiPcPwP-3
references:
- https://stack.chaitin.com/vuldb/detail/261e0c49-ead8-4a1a-b7bd-c388fdb2847a
---

# 网御星云SSLVPN /FileManager.jsp 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_sv1CqAtGkE7ixNUiuSQMe4-Qo6-EWVXo68JHhwlGcFgf4IV8AN9ygu9MniCeM2zJpTMBddwbHvaTiIXXaSacbzdDVaZKlcXrHEsvViPJS_9erSBOdSpqaohZYzRiPcPwP-3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：网御星云
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

网御星云 SSL VPN 是采用SSL协议来实现远程接入的一种新型VPN技术 网御星云 SSL VPN 存在文件上传漏洞，攻击者可通过该漏洞直接上传一个webshell到服务器上，获取服务器权限，进⽽控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/261e0c49-ead8-4a1a-b7bd-c388fdb2847a
