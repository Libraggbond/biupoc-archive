---
title: 用友NC /portal/pt/portaltemplate/importTemplate XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入,两高一弱2025
vendor: 用友
product: 用友NC
published: '2025-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YtRsy0RByf1jT29hge36Zgeu8VVOSAYH4ulq3BvbqSIraPVBojQJH78p3VRNg1RB2Ye3-e9BC4WL-nSvbE42exBc9syhOmkNqdVt_CsHx6RRxFB2P23rB2mvz4Q
references:
- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://www.ufida168.com/case_detail/3064.html
- https://avd.aliyun.com/detail?id=AVD-2025-1773589
---

# 用友NC /portal/pt/portaltemplate/importTemplate XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YtRsy0RByf1jT29hge36Zgeu8VVOSAYH4ulq3BvbqSIraPVBojQJH78p3VRNg1RB2Ye3-e9BC4WL-nSvbE42exBc9syhOmkNqdVt_CsHx6RRxFB2P23rB2mvz4Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入,两高一弱2025
- **影响产品**：用友NC
- **收录日期**：2025-07-17
- **PoC 状态**：Not yet public

## 描述

用友NC是一款企业管理软件，提供全面的企业资源计划（ERP）解决方案。该漏洞存在于 /portal/pt/portaltemplate/importTemplate 接口中，攻击者可以通过上传恶意文件（如包含XXE攻击的XML文件）来利用该漏洞，可能导致服务器敏感信息泄露或进一步的安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://www.ufida168.com/case_detail/3064.html
- https://avd.aliyun.com/detail?id=AVD-2025-1773589
