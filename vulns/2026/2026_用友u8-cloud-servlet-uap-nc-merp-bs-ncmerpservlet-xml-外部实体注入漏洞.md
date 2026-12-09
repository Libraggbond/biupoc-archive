---
title: 用友U8 Cloud /servlet/~uap/nc.merp.bs.NCMERPServlet XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入
vendor: 用友
product: 用友U8 Cloud
published: '2026-04-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Slxp8KV9PpO9p9DS13f47Gv_-AwxEHH8N_SLwUBWupGO4FXH_GfGlXKJcqrRN4Tk3N2LNXN4TR3Xn2rbPMF0XbJHZj7461FCWEqYjr8xBI0O2gUgbUUfcbND48VmL-9tvorVGuF8o3IQ
references:
- https://cn-sec.com/archives/2416894.html
- https://cloud.tencent.com/developer/article/2416087
- https://blog.csdn.net/qq_36618918/article/details/135402449
- http://www.yxfzedu.com/article/4675
- https://cn-sec.com/archives/2523557.html
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
---

# 用友U8 Cloud /servlet/~uap/nc.merp.bs.NCMERPServlet XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Slxp8KV9PpO9p9DS13f47Gv_-AwxEHH8N_SLwUBWupGO4FXH_GfGlXKJcqrRN4Tk3N2LNXN4TR3Xn2rbPMF0XbJHZj7461FCWEqYjr8xBI0O2gUgbUUfcbND48VmL-9tvorVGuF8o3IQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2026-04-24
- **PoC 状态**：Not yet public

## 描述

用友U8Cloud（Yonyou U8Cloud）是用友网络科技股份有限公司推出的面向中大型企业的云管理平台，是基于云架构的企业级ERP解决方案。该产品涵盖财务管理、供应链管理、人力资源管理、客户关系管理、资产管理等核心业务模块，支持多组织、多账簿、多币种的复杂业务场景，广泛应用于制造、能源、交通、金融、建筑等国民经济重点行业。用友U8Cloud /servlet/~uap/nc.merp.bs.NCMERPServlet 接口存在XML外部实体注入漏洞，攻击者可通过构造恶意XML实体发起外部请求，可能导致内网端口扫描、敏感信息泄露等危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2416894.html
- https://cloud.tencent.com/developer/article/2416087
- https://blog.csdn.net/qq_36618918/article/details/135402449
- http://www.yxfzedu.com/article/4675
- https://cn-sec.com/archives/2523557.html
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
