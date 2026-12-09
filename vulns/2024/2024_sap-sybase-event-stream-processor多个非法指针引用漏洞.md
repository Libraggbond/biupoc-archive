---
title: SAP Sybase Event Stream Processor多个非法指针引用漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: ''
product: SAP Sybase Event Stream Processor
published: '2024-06-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GxBV8OvElSZN-TCvwYtA0IubYCTvP7ZKEoqXVpdnpzBb_66qS2NCiMK-czmKquetuXTu9Xaw8R2AsEp6OPfjXaT8KXl1mi__04hYP10vKWFZcljLnGpfkgrw
references:
- https://isecurity.huawei.com/security/wiki/ips/detail?threatId=255570
---

# SAP Sybase Event Stream Processor多个非法指针引用漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GxBV8OvElSZN-TCvwYtA0IubYCTvP7ZKEoqXVpdnpzBb_66qS2NCiMK-czmKquetuXTu9Xaw8R2AsEp6OPfjXaT8KXl1mi__04hYP10vKWFZcljLnGpfkgrw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：SAP Sybase Event Stream Processor
- **收录日期**：2024-06-21
- **PoC 状态**：Not yet public

## 描述

SAP Sybase Event Stream Processor(ESP)中存在多个非法指针引用漏洞，这些漏洞是由于监听服务对XMLRPC请求中的指针变量检验不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://isecurity.huawei.com/security/wiki/ips/detail?threatId=255570
