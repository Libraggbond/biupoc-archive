---
title: 用友U8Cloud /ServiceDispatcherServlet 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 用友U8Cloud
published: '2026-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5twbesBHTpxDF2DvVNxJVT2Mi6GZ3r0fIRj9mbrFwHouP02KLIktX9wRx5bX3KprPin1DzvzmHeV5ptXI0U4zII4OmrynA23dBcVfTZk5Xc81A
references:
- https://gobysec.net/updates#
---

# 用友U8Cloud /ServiceDispatcherServlet 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5twbesBHTpxDF2DvVNxJVT2Mi6GZ3r0fIRj9mbrFwHouP02KLIktX9wRx5bX3KprPin1DzvzmHeV5ptXI0U4zII4OmrynA23dBcVfTZk5Xc81A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：用友U8Cloud
- **收录日期**：2026-07-24
- **PoC 状态**：Not yet public

## 描述

用友U8Cloud（Yonyou U8Cloud）是用友网络科技股份有限公司面向大型企业集团推出的企业级ERP云管理平台，提供财务、供应链、人力资源、资产管理等核心业务模块，支持多组织、多账簿、多币种复杂业务场景，广泛应用于制造、能源、交通、金融等国民经济重点行业。用友U8Cloud /ServiceDispatcherServlet 接口存在反序列化漏洞，攻击者可通过构造恶意数据包实现任意文件写入，获取服务器控制权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
