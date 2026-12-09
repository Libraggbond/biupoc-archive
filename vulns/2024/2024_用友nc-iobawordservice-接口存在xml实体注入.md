---
title: 用友NC IObaWordService 接口存在XML实体注入
cve: ''
severity: 高危
type: XXE
vendor: 用友
product: 用友NC
published: '2024-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/chqO-d8qvqxLvcrbzDwZaQjTWOEnBsj3Z0LDl0eQEftVuqUdwPDXMXC8geUuUEhs8hP5dgtCi3OnlGvOo_VBGuQPf1WQOxphaYDAZKR1PA
references:
- https://www.ddpoc.com/DVB-2024-6202.html
- https://cn-sec.com/archives/2387999.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20uapws%20wsdl%20XXE%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-23770
- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://www.ufida168.com/case_detail/3064.html
- https://cn-sec.com/archives/3587790.html
---

# 用友NC IObaWordService 接口存在XML实体注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/chqO-d8qvqxLvcrbzDwZaQjTWOEnBsj3Z0LDl0eQEftVuqUdwPDXMXC8geUuUEhs8hP5dgtCi3OnlGvOo_VBGuQPf1WQOxphaYDAZKR1PA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XXE
- **影响产品**：用友NC
- **收录日期**：2024-03-27
- **PoC 状态**：Not yet public

## 描述

用友NC nc.itf.bap.oba.IObaWordService XXE漏洞，攻击者可构造恶意请求使YonYou NC 请求恶意的XML文档，从而触发XXE，从而可造成敏感信息泄漏等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6202.html
- https://cn-sec.com/archives/2387999.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20uapws%20wsdl%20XXE%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-23770
- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://www.ufida168.com/case_detail/3064.html
- https://cn-sec.com/archives/3587790.html
