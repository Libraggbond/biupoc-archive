---
title: 致远M3 Server /mobile_portal/api/pns/message/send/batch/6_1sp1 反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: 致远M3 Server
published: '2023-08-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kmL5XjeCJE-w4Dn2jhGJMpMZsKzga8-C4SUB37h5ItYXEg882ksXckFHhpN7ptRDWOJMzBSJUoZVvzGBnKWmgP0dV5j2Qf98EwxNIIX4S6nZ-FUZv1iecF8Xb5afDUjt245JQCKPv36tkNBp9hM
references:
- https://stack.chaitin.com/vuldb/detail/af45a711-53f9-463a-a4a0-6aff166bd9ef
---

# 致远M3 Server /mobile_portal/api/pns/message/send/batch/6_1sp1 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kmL5XjeCJE-w4Dn2jhGJMpMZsKzga8-C4SUB37h5ItYXEg882ksXckFHhpN7ptRDWOJMzBSJUoZVvzGBnKWmgP0dV5j2Qf98EwxNIIX4S6nZ-FUZv1iecF8Xb5afDUjt245JQCKPv36tkNBp9hM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：致远M3 Server
- **收录日期**：2023-08-14
- **PoC 状态**：Not yet public

## 描述

M3移动办公是致远互联打造的一站式智能工作平台，提供全方位的企业移动业务管理，致力于构建以人为中心的智能化移动应用场景，促进人员工作积极性和创造力，提升企业效率和效能，是为企业量身定制的移动智慧协同平台。 在致远M3 server的/mobile_portal/api/pns/message/send/batch/6_1sp1接口存在反序列化漏洞，导致可以造成反序列化远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/af45a711-53f9-463a-a4a0-6aff166bd9ef
