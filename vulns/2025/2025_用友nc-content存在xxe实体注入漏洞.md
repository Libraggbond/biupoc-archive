---
title: 用友NC content存在XXE实体注入漏洞
cve: ''
severity: 中危
type: XML注入
vendor: 用友
product: 用友NC
published: '2025-08-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/itF4_TJSRlmzMs6al_hN0y58SoJMP1163MfgpAEyWwClGlGzIl7h66yzcY0b2lU_-UUoDB6puJxX0s49DRQiqMQte2iOMw
references:
- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://mrxn.net/jswz/yonyou-nc-IServiceEntryPoint-getResult-xxe.html
- https://www.ddpoc.com/DVB-2024-6202.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20uapws%20wsdl%20XXE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2517579.html
- https://avd.aliyun.com/detail?id=AVD-2022-1395691
- https://www.cnblogs.com/pa0fu/p/18269348
- https://zone.huoxian.cn/d/201-ncxxe
- https://cn-sec.com/archives/2280072.html
- https://www.ddpoc.com/DVB-2024-6509.html
---

# 用友NC content存在XXE实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/itF4_TJSRlmzMs6al_hN0y58SoJMP1163MfgpAEyWwClGlGzIl7h66yzcY0b2lU_-UUoDB6puJxX0s49DRQiqMQte2iOMw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XML注入
- **影响产品**：用友NC
- **收录日期**：2025-08-28
- **PoC 状态**：Not yet public

## 描述

用友NC系统中的 content模块存在 XML 实体注入漏洞，该漏洞允许攻击者通过构造恶意的 XML 输入，利用系统对 XML数据的处理不当，进行恶意代码执行或数据泄露。攻击者可以利用此漏洞向系统发送特制的 XML数据，导致敏感信息被获取或系统功能被未授权访问。此类安全隐患可能对企业的业务流程和数据安全造成严重影响，因此需要及时修复和加强对 XML输入的验证与过滤，以防止潜在的攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://mrxn.net/jswz/yonyou-nc-IServiceEntryPoint-getResult-xxe.html
- https://www.ddpoc.com/DVB-2024-6202.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20uapws%20wsdl%20XXE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2517579.html
- https://avd.aliyun.com/detail?id=AVD-2022-1395691
- https://www.cnblogs.com/pa0fu/p/18269348
- https://zone.huoxian.cn/d/201-ncxxe
- https://cn-sec.com/archives/2280072.html
- https://www.ddpoc.com/DVB-2024-6509.html
