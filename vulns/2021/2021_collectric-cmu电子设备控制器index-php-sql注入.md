---
title: Collectric CMU电子设备控制器index.php-SQL注入
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: Collectric CMU
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3xVnBGAdsnUX-83_pH5DtQAU3kYWJOPsLygmfiAM7vbQnq-6eR57GIkLSGz_tq3sNG4Wkl6EKWXOFxB2-fWXoPbqLmeu92lvASg9JPruBGst
references:
- https://www.ddpoc.com/DVB-2021-151.html
---

# Collectric CMU电子设备控制器index.php-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3xVnBGAdsnUX-83_pH5DtQAU3kYWJOPsLygmfiAM7vbQnq-6eR57GIkLSGz_tq3sNG4Wkl6EKWXOFxB2-fWXoPbqLmeu92lvASg9JPruBGst) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：Collectric CMU
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Collectric CMU 【涉及版本】Collectric CMU 1.0 【漏洞描述】 CollectricCMU是瑞典制造的用于诸如汽车加热器、露营地等电子设备的控制器设备，由运行Linux2.6.30的具有PHP管理接口的NGW板供电。登陆页面存在sql盲注漏洞，可造成数据泄露，甚至服务器被入侵。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-151.html
