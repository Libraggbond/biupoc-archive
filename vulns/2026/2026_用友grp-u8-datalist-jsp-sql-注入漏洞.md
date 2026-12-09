---
title: 用友GRP-U8 /datalist.jsp SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友GRP U8
published: '2026-04-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o77oSQc4xh_vKLlSBg78a7K31hFoxfpLwAdxPXz4JQFgjaXzqdc8zkewVsCwypWqc2Jrs_a5FQziVif485mnvXzseY4
references:
- https://www.cnblogs.com/pursue-security/p/17775853.html
- https://blog.csdn.net/xuandao_ahfengren/article/details/141156458
- https://cn-sec.com/archives/2061650.html
---

# 用友GRP-U8 /datalist.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o77oSQc4xh_vKLlSBg78a7K31hFoxfpLwAdxPXz4JQFgjaXzqdc8zkewVsCwypWqc2Jrs_a5FQziVif485mnvXzseY4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友GRP U8
- **收录日期**：2026-04-24
- **PoC 状态**：Not yet public

## 描述

用友GRP-U8（Yonyou GRP-U8）是用友网络科技股份有限公司推出的面向政府及事业单位的财务管理软件，是基于云计算架构的新一代政府财务一体化解决方案。该产品涵盖预算管理、账务处理、报表管理、资产管理、工资管理、财务分析等核心业务模块，支持多级政府财务统一管理、多账簿核算、多币种处理，广泛应用于各级政府机关、事业单位、公立医院、学校等公共部门。用友GRP-U8 /datalist.jsp 接口存在SQL注入漏洞，攻击者可通过构造恶意SQL语句获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pursue-security/p/17775853.html
- https://blog.csdn.net/xuandao_ahfengren/article/details/141156458
- https://cn-sec.com/archives/2061650.html
