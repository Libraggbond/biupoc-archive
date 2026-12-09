---
title: likeshop单商户商城系统 formImage 任意文件上传
cve: ''
severity: 高危
type: 任意文件上传
vendor: ''
product: SHOP++
published: '2023-11-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QIT4TWFUF8NmpSf_8Eo5PUcd9UHN8IyN7PFn3gglnmbYq305SR2uuXgDEjVMd27yYMq0HvBJFWwMN8zb5z00Y0vnCy2Mh603Vif6xNlOjO4ZxXlklQ
references:
- https://www.ddpoc.com/DVB-2023-5555.html
---

# likeshop单商户商城系统 formImage 任意文件上传

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QIT4TWFUF8NmpSf_8Eo5PUcd9UHN8IyN7PFn3gglnmbYq305SR2uuXgDEjVMd27yYMq0HvBJFWwMN8zb5z00Y0vnCy2Mh603Vif6xNlOjO4ZxXlklQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：SHOP++
- **收录日期**：2023-11-23
- **PoC 状态**：Not yet public

## 描述

likeshop单商户标准商城系统适用于B2C、单商户、自营商城场景。完美契合私域流量变现闭环交易使用。系统拥有丰富的营销玩法，强大的分销能力，支持电子面单和小程序直播等功能。formImage接口存在任意文件上传漏洞，由于系统对用户上传的文件类型未作任何过滤和限制，未授权的攻击者可以通过此接口上传恶意后门文件获取服务器信息或权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5555.html
