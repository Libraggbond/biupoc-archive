---
title: IBM BladeCenter高级管理模块 'private/login.ssi' 权限许可和访问控制漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: IBM BladeCenter
published: '2009-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jZ5jZVycuv-B8SUIUjAT_IkzlnPtMqmkae15pBb1q1zsF-DVdgFqITKvz7Qs32r28D2v_mDMeYiWa0u7Cw--RULA0H9M0lonn3UOSro_QpzBcLGTRWM-irpKmfSVvxxS1sFhjIwvrMDfEVHxaeMQfB_S
references: []
---

# IBM BladeCenter高级管理模块 'private/login.ssi' 权限许可和访问控制漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jZ5jZVycuv-B8SUIUjAT_IkzlnPtMqmkae15pBb1q1zsF-DVdgFqITKvz7Qs32r28D2v_mDMeYiWa0u7Cw--RULA0H9M0lonn3UOSro_QpzBcLGTRWM-irpKmfSVvxxS1sFhjIwvrMDfEVHxaeMQfB_S) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：IBM BladeCenter
- **收录日期**：2009-04-14
- **PoC 状态**：Not yet public

## 描述

IBM BladeCenter是美国IBM公司的系列高性能刀片服务器。 BladeCenter所使用的高级管理模块(AMM)的Web管理接口没有正确地过滤用户所提交的输入和请求。AMM没有验证HTTP请求的来源，如果通过认证的管理员受骗查看了恶意的HTML内容的话，向AMM的Web管理接口提交恶意表单就可以完全获得管理员权限。由于管理界面允许No session timeout选项，如果没有从浏览器清除缓存的认证凭据的话，即使已经关闭了包含有管理界面的标签页，用户仍可能受这种攻击的影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
