---
title: 用友NC /portal/pt/portalcombo/importCombo XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入
vendor: 用友
product: 用友NC
published: '2025-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8SWzNYj9csUmd9pa6hziN8JXCQDt651E9e926KlUnQfpA2qBuittSPteAtmAH3VRNQh8cGMaQSds-ahg9VZNYKlREObo6GpN2aMZknY5kUGcqGx_McNz1Bc
references:
- https://mrxn.net/jswz/yonyou-nc-portalcombo-importCombo-xxe.html
- https://www.ufida168.com/case_detail/4610.html
- https://www.ufida168.com/case_detail/4635.html
- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://www.ufida168.com/case_detail/3064.html
- https://www.sxxdckj.com/cms/a/yong-you-wang-luo-ke-ji-gu-fen-you-xian-gong-si-yong-you-NC-cun-zai-XML-shi-ti-zhu-ru-lou-dong.html
- http://cn-sec.com/archives/4357266.html
---

# 用友NC /portal/pt/portalcombo/importCombo XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8SWzNYj9csUmd9pa6hziN8JXCQDt651E9e926KlUnQfpA2qBuittSPteAtmAH3VRNQh8cGMaQSds-ahg9VZNYKlREObo6GpN2aMZknY5kUGcqGx_McNz1Bc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入
- **影响产品**：用友NC
- **收录日期**：2025-12-05
- **PoC 状态**：Not yet public

## 描述

用友NC系统的 /portal/pt/portalcombo/importCombo 接口存在XML外部实体注入（XXE）漏洞。该接口在处理文件上传请求时，未对上传的XML文件进行严格的安全校验，允许攻击者注入恶意XML代码并引用外部实体。攻击者可构造包含DNSlog地址的恶意XML payload，诱导服务器解析并访问指定DNSlog服务器，通过DNSlog记录验证漏洞存在。该漏洞可能导致服务器本地敏感文件读取、内部网络探测、敏感信息泄露等严重安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-portalcombo-importCombo-xxe.html
- https://www.ufida168.com/case_detail/4610.html
- https://www.ufida168.com/case_detail/4635.html
- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://www.ufida168.com/case_detail/3064.html
- https://www.sxxdckj.com/cms/a/yong-you-wang-luo-ke-ji-gu-fen-you-xian-gong-si-yong-you-NC-cun-zai-XML-shi-ti-zhu-ru-lou-dong.html
- http://cn-sec.com/archives/4357266.html
