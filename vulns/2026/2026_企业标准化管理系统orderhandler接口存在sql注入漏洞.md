---
title: 企业标准化管理系统OrderHandler接口存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: ''
published: '2026-10-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FAMOAGs5lmzR8RDv-9ea8ybOW4HmG7rSccMljE9hV9g-ktqYxBvI__TGKHZMRkQrWHFj1dvJltPO0g0KtKCVoKvxDag0UahsqLEE6vdev9WCr_SNiV003MHUVM2g
references:
- https://www.ddpoc.com/DVB-2026-11819.html
---

# 企业标准化管理系统OrderHandler接口存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FAMOAGs5lmzR8RDv-9ea8ybOW4HmG7rSccMljE9hV9g-ktqYxBvI__TGKHZMRkQrWHFj1dvJltPO0g0KtKCVoKvxDag0UahsqLEE6vdev9WCr_SNiV003MHUVM2g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **收录日期**：2026-10-10
- **PoC 状态**：Not yet public

## 描述

润申企业标准化管理系统为润申标准化技术服务（上海）有限公司开发运营。 /PDCA/ashx/OrderHandler.ashx接口存在 SQL注入漏洞，接口接收用户可控参数后，未做严格过滤与转义，直接拼接进入 MSSQL SQL语句执行。攻击者无需登录认证，即可构造注入载荷执行任意数据库查询操作，可读取订单、人员、账号等敏感业务数据，极端情况下可篡改数据、获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11819.html
