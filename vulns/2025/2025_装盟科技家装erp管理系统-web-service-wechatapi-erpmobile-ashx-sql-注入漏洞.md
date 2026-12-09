---
title: 装盟科技家装ERP管理系统 /WEB_SERVICE/WeChatAPI_ERPMobile.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2025
vendor: ''
product: 装盟科技家装ERP管理系统
published: '2025-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PpGUr3WPPbuhe2Z75uqsQUZ5PB3n3xACCyf-wB0_o79my0qpNxdmcJNdYmv2RPmdd5RNi196JwBFpbRDDuSAVGvL6Epov-MyUC857xL_JE0WGuS8BEzeuBWm_dJa6z_YgJPckdITdm42JY80YGyZn7RuoA
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-57615
- https://avd.aliyun.com/detail?id=AVD-2021-896512
- https://nosec.org/m/share/5899.html
- https://www.gm7.org/archives/152
- https://cn-sec.com/archives/4704685.html
- https://ddpoc.com/DVB-2025-9499.html
- https://stack.chaitin.com/vuldb/detail/9120301b-a137-409c-bf81-160c54f1851e
- https://avd.aliyun.com/detail?id=AVD-2021-896436
---

# 装盟科技家装ERP管理系统 /WEB_SERVICE/WeChatAPI_ERPMobile.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PpGUr3WPPbuhe2Z75uqsQUZ5PB3n3xACCyf-wB0_o79my0qpNxdmcJNdYmv2RPmdd5RNi196JwBFpbRDDuSAVGvL6Epov-MyUC857xL_JE0WGuS8BEzeuBWm_dJa6z_YgJPckdITdm42JY80YGyZn7RuoA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2025
- **影响产品**：装盟科技家装ERP管理系统
- **收录日期**：2025-07-18
- **PoC 状态**：Not yet public

## 描述

装盟科技家装ERP管理系统的 /WEB_SERVICE/WeChatAPI_ERPMobile.ashx 接口存在SQL注入漏洞。攻击者可通过构造恶意的HTTP请求参数，将恶意SQL代码注入到后端数据库查询中，从而绕过身份验证、窃取敏感数据或执行未授权的数据库操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2020-57615
- https://avd.aliyun.com/detail?id=AVD-2021-896512
- https://nosec.org/m/share/5899.html
- https://www.gm7.org/archives/152
- https://cn-sec.com/archives/4704685.html
- https://ddpoc.com/DVB-2025-9499.html
- https://stack.chaitin.com/vuldb/detail/9120301b-a137-409c-bf81-160c54f1851e
- https://avd.aliyun.com/detail?id=AVD-2021-896436
