---
title: EnjoySCM 供应链管理系统 /BackCommunication/wcfCommunicate.svc SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: EnjoySCM
published: '2026-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vj_NqADy5a-Xw2VuNvJOHDUov1sk_0KidG-yk_PQmrv8lqHnQ-dT04UODRO1c7c7N-YQYw9HSJjNo8-qjeumGISdA9slU56cP3_eHU9sIge1KHudel8SU6oTDEmVun458vDkHwtc1p0
references:
- https://blog.csdn.net/m0_49360718/article/details/129210329
- https://github.com/SleepingBag945/dddd
- https://github.com/eeeeeeeeee-code/POC
- https://zhuanlan.zhihu.com/p/4249525215
- https://www.gitlink.org.cn/dnrops/wy876_POC
---

# EnjoySCM 供应链管理系统 /BackCommunication/wcfCommunicate.svc SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vj_NqADy5a-Xw2VuNvJOHDUov1sk_0KidG-yk_PQmrv8lqHnQ-dT04UODRO1c7c7N-YQYw9HSJjNo8-qjeumGISdA9slU56cP3_eHU9sIge1KHudel8SU6oTDEmVun458vDkHwtc1p0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：EnjoySCM
- **收录日期**：2026-07-20
- **PoC 状态**：Not yet public

## 描述

EnjoySCM（供应链管理系统）是基于Windows Communication Foundation (WCF)技术构建的供应链管理平台。该产品涵盖采购管理、销售管理、库存管理、物流管理等核心业务模块，支持多组织、多仓库的复杂供应链业务场景，广泛应用于制造业、零售业、物流业等行业的供应链管理。EnjoySCM /BackCommunication/wcfCommunicate.svc 接口存在SQL注入漏洞，攻击者可获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/m0_49360718/article/details/129210329
- https://github.com/SleepingBag945/dddd
- https://github.com/eeeeeeeeee-code/POC
- https://zhuanlan.zhihu.com/p/4249525215
- https://www.gitlink.org.cn/dnrops/wy876_POC
