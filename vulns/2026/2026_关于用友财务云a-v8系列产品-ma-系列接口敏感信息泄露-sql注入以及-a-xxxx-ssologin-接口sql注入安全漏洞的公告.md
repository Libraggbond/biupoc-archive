---
title: 关于用友财务云A++V8系列产品(ma)系列接口敏感信息泄露、SQL注入以及(/A/XXXX/ssoLogin)接口SQL注入安全漏洞的公告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: 用友财务云A++V8系列产品
published: '2026-04-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VIaf6UAIOb4xypAPgCf5Qx8VcOPPyoqwKMmTH9FlEjwWsAeCSctjbcWQjkgh3n4UCNDrzlSGo2kM8tTi_LUT97vKbQMvdIR9Yt-ggC0U6sthf4nLFnT74aCcAG6Qw8wQA6CkpEv_lHgL08P-au4gA-VSAR6TzEGsPFlYV3fM9o14szGzg23gZ1NTVWTO3OUIpU0TYcDewcbK_MrJwkU
references:
- https://www.ufida168.com/case_detail/4408.html
- https://www.ufida168.com/case_detail/6271.html
- https://www.ufida168.com/case2/141.html
---

# 关于用友财务云A++V8系列产品(ma)系列接口敏感信息泄露、SQL注入以及(/A/XXXX/ssoLogin)接口SQL注入安全漏洞的公告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VIaf6UAIOb4xypAPgCf5Qx8VcOPPyoqwKMmTH9FlEjwWsAeCSctjbcWQjkgh3n4UCNDrzlSGo2kM8tTi_LUT97vKbQMvdIR9Yt-ggC0U6sthf4nLFnT74aCcAG6Qw8wQA6CkpEv_lHgL08P-au4gA-VSAR6TzEGsPFlYV3fM9o14szGzg23gZ1NTVWTO3OUIpU0TYcDewcbK_MrJwkU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：用友财务云A++V8系列产品
- **收录日期**：2026-04-24
- **PoC 状态**：Not yet public

## 描述

用友财务云A++V8产品ma系列接口(seletMaEmpListForPrsCalc、selectMaUser等)存在未授权访问，未对请求参数进行预编译及校验，掌握传参规则后可能导致服务端的正常响应泄露敏感信息，造成敏感信息泄露及SQL注入风险隐患；同时(/A/XXXX/ssoLogin)废弃接口存在SQL注入，未屏蔽访问造成一定风险隐患。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ufida168.com/case_detail/4408.html
- https://www.ufida168.com/case_detail/6271.html
- https://www.ufida168.com/case2/141.html
