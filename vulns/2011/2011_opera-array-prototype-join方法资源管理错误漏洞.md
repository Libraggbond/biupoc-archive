---
title: Opera Array.prototype.join方法资源管理错误漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: Opera
published: '2011-07-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rNxBGPg3be5jWump6wkZ87ppGn_qd5ky1RoVyzuVaDMDW12mcZZzaPulhQPPVsIpiyaU05Vch4BArb_yFdLqLaIUZEs5WJmg3dbQjpv8ySKEEmY
references:
- https://stack.chaitin.com/vuldb/detail/5efa1703-cba5-40d3-9b3f-dcf42161add9
---

# Opera Array.prototype.join方法资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rNxBGPg3be5jWump6wkZ87ppGn_qd5ky1RoVyzuVaDMDW12mcZZzaPulhQPPVsIpiyaU05Vch4BArb_yFdLqLaIUZEs5WJmg3dbQjpv8ySKEEmY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Opera
- **收录日期**：2011-07-01
- **PoC 状态**：Not yet public

## 描述

Opera是挪威欧朋（Opera Software）公司所开发的一款Web浏览器，它支持多窗口浏览、可定制用户界面等。 Opera 11.50之前版本的Array.prototype.join方法中存在资源管理错误漏洞。远程攻击者可借助包含初始holes的非数组对象导致拒绝服务（应用程序崩溃）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/5efa1703-cba5-40d3-9b3f-dcf42161add9
