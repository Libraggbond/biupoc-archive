---
title: 用友 U8cloud /service/XChangeServlet SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 用友
product: 用友U8cloud
published: '2026-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/T9_sxoa6MWO5RE9hvSY1wUdrNARXoGt3GGBTLdR49VEGMqmp_4F7CbEw1sKQ03bEUyKp8j5DBb_WqI7WD2AYxO0d2K3kjdxgphh6xAvpFA
references:
- https://zhuanlan.zhihu.com/p/2058234031251124263
- https://security.yonyou.com/
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-u8-cloud-xchangeservlet-xxe.yaml
- http://cn-sec.com/archives/3073465.html
---

# 用友 U8cloud /service/XChangeServlet SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/T9_sxoa6MWO5RE9hvSY1wUdrNARXoGt3GGBTLdR49VEGMqmp_4F7CbEw1sKQ03bEUyKp8j5DBb_WqI7WD2AYxO0d2K3kjdxgphh6xAvpFA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：用友U8cloud
- **收录日期**：2026-07-20
- **PoC 状态**：Not yet public

## 描述

用友 U8cloud 是用友网络科技股份有限公司面向大中型企业推出的云端企业管理软件，是基于云计算和移动互联技术打造的企业级ERP解决方案。该产品提供财务管理、供应链管理、人力资源管理、客户关系管理等核心业务模块，支持多组织、多账簿、多币种的复杂业务场景，广泛应用于制造业、流通业、服务业等国民经济重点行业。用友 U8cloud /service/XChangeServlet 接口存在SQL时间盲注漏洞，攻击者可利用该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/2058234031251124263
- https://security.yonyou.com/
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-u8-cloud-xchangeservlet-xxe.yaml
- http://cn-sec.com/archives/3073465.html
