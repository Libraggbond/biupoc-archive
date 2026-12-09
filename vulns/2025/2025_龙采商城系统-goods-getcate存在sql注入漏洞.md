---
title: 龙采商城系统 /goods/getcate存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 龙采商城系统
published: '2025-02-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/q54LVMtzd_BEdGd1AB1v2veU9gOU-U02mLr1hpJPolvRQjtMOOjWXjwCVe_LGe75kIiXR8esqH_LH2dyFvVb2AJc0bizFALLisHji6-hVhra
references:
- https://ddpoc.com/DVB-2025-8769.html
---

# 龙采商城系统 /goods/getcate存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/q54LVMtzd_BEdGd1AB1v2veU9gOU-U02mLr1hpJPolvRQjtMOOjWXjwCVe_LGe75kIiXR8esqH_LH2dyFvVb2AJc0bizFALLisHji6-hVhra) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：龙采商城系统
- **收录日期**：2025-02-13
- **PoC 状态**：Not yet public

## 描述

龙采科技集团有限责任公司龙采商城系统是一款可以多店铺入驻的多用户商城系统，可同时实现平台自营及第三方商家入驻等模式。系统后台/goods/getCate接口存在未授权SQL注入，可直接暴露出数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-8769.html
