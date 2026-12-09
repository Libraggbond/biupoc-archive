---
title: 用友U8cloud TableInputOperServlet 反序列化漏洞
cve: ''
severity: 严重
type: 远程命令执行,反序列化漏洞
vendor: 用友
product: 用友U8+
published: '2023-12-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/80x1bcp1yUvUlPcOHYkxjIzbi6JHuFqVgKE8eE5cPZpsX53JDIRzRBwwAqGC4S_ve6CS2U_eF4Y_vN16CG1F-KTJ9KNT4t7Uf75Fvj62Tbez
references:
- https://www.ddpoc.com/DVB-2023-5792.html
---

# 用友U8cloud TableInputOperServlet 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/80x1bcp1yUvUlPcOHYkxjIzbi6JHuFqVgKE8eE5cPZpsX53JDIRzRBwwAqGC4S_ve6CS2U_eF4Y_vN16CG1F-KTJ9KNT4t7Uf75Fvj62Tbez) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行,反序列化漏洞
- **影响产品**：用友U8+
- **收录日期**：2023-12-22
- **PoC 状态**：Not yet public

## 描述

用友U8cloud是用友推出的新一代云ERP，主要聚焦成长型、创新型企业，提供企业级云ERP整体解决方案，全面支持多组织业务协同、营销创新、智能财务、人力服务，构建产业链制造平台，融合用友云服务，实现企业互联网资源连接、共享、协同，赋能中国成长型企业高速发展、云化创新。用友U8cloud 全版本存在反序列化漏洞。未经授权的攻击者可以通过 TableInputOperServlet类构造特制的请求包进行反序列化漏洞利用，进而达到命令执行的效果，导致服务器被控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5792.html
